import sys, time, json
import numpy as np, pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import RandomizedSearchCV, TimeSeriesSplit
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from xgboost import XGBRegressor

P = "../data/processed/"
M = pd.read_csv(P + "master_model_ready_features.csv").sort_values("utc_timestamp").reset_index(drop=True)
S = pd.read_csv(P + "solar_features.csv"); sy = pd.read_csv(P + "solar_target.csv").iloc[:, 0]
W = pd.read_csv(P + "wind_features.csv");  wy = pd.read_csv(P + "wind_target.csv").iloc[:, 0]

# common rows: drop first 168 h so every feature set has the same test period
C = M.iloc[168:].reset_index(drop=True)
assert len(C) == len(S) == len(W)
assert np.allclose(C["DE_solar_generation_actual"].values, sy.values), "solar misaligned"
assert np.allclose(C["DE_wind_generation_actual"].values, wy.values), "wind misaligned"

same_hour = ["DE_load_actual_entsoe_transparency","DE_solar_generation_actual","DE_wind_generation_actual",
             "temperature_C","humidity_pct","cloud_cover_pct","wind_speed_ms","precipitation_mm"]
drop_common = ["utc_timestamp","time","DE_LU_price_day_ahead","renewable_generation","renewable_share_pct"]
hist = ["load_lag_1","load_lag_24","load_lag_168","rolling_mean_24"]

def sets(target):
    tgt = {"demand":"DE_load_actual_entsoe_transparency","solar":"DE_solar_generation_actual","wind":"DE_wind_generation_actual"}[target]
    out = {}
    if target == "demand":
        strict = [c for c in C.columns if c not in drop_common + same_hour]
        out["One-hour-ahead (final)"] = C[strict]
        now = [c for c in C.columns if c not in drop_common + [tgt]]
        out["Nowcast (same-hour inputs added)"] = C[now]
    else:
        orig = [c for c in C.columns if c not in drop_common + [tgt] + hist]
        out["Same-hour inputs, no history"] = C[orig]
        cal = [c for c in C.columns if c not in drop_common + [tgt] + hist + same_hour]
        out["Calendar and capacity only (no history, no same-hour)"] = C[cal]
        strict = S if target == "solar" else W
        out["One-hour-ahead (final)"] = strict
        extra = [c for c in same_hour if c != tgt]
        out["Nowcast (same-hour inputs added)"] = pd.concat([strict, C[extra]], axis=1)
    return out, C[tgt]

def search_space(name):
    if name == "RF":
        return RandomForestRegressor(random_state=42, n_jobs=-1), {
            "n_estimators":[100,200],"max_depth":[10,16,None],"min_samples_leaf":[1,3,5],"max_features":[0.5,0.8,1.0]}
    return XGBRegressor(objective="reg:squarederror", random_state=42, n_jobs=-1), {
        "n_estimators":[200,400],"max_depth":[4,6,8],"learning_rate":[0.03,0.05,0.1],"subsample":[0.8,1.0],"colsample_bytree":[0.8,1.0]}

def metrics(y, p):
    return dict(MAE=mean_absolute_error(y,p), RMSE=float(np.sqrt(mean_squared_error(y,p))), R2=r2_score(y,p))

targets = sys.argv[1].split(",")
N_ITER = int(sys.argv[2]) if len(sys.argv) > 2 else 6
rows = []
for target in targets:
    fs, y = sets(target)
    cut = int(len(y) * 0.8)
    for fname, X in fs.items():
        Xtr, Xte, ytr, yte = X.iloc[:cut], X.iloc[cut:], y.iloc[:cut], y.iloc[cut:]
        # Linear Regression (no settings to tune)
        t0 = time.time()
        lr = make_pipeline(StandardScaler(), LinearRegression()).fit(Xtr, ytr)
        p = lr.predict(Xte); 
        if target == "solar": p = np.clip(p, 0, None)
        rows.append(dict(Target=target, FeatureSet=fname, Model="Linear Regression", Features=X.shape[1], **metrics(yte,p), Params="-"))
        for name in ["RF","XGB"]:
            est, grid = search_space(name)
            rs = RandomizedSearchCV(est, grid, n_iter=N_ITER, cv=TimeSeriesSplit(n_splits=3),
                                    scoring="neg_mean_absolute_error", random_state=42, n_jobs=1)
            rs.fit(Xtr, ytr)
            p = rs.best_estimator_.predict(Xte)
            if target == "solar": p = np.clip(p, 0, None)
            rows.append(dict(Target=target, FeatureSet=fname, Model={"RF":"Random Forest","XGB":"XGBoost"}[name],
                             Features=X.shape[1], **metrics(yte,p), Params=json.dumps(rs.best_params_)))
            print(target, fname, name, round(rows[-1]["MAE"],2), round(rows[-1]["R2"],4), f"{time.time()-t0:.0f}s", flush=True)
        pd.DataFrame(rows).to_csv(f"../data/dashboard/model_grid_part_{'_'.join(targets)}.csv", index=False)
print("DONE")

# Combine into the dashboard file when all three targets have been run
import os
parts = [f"../data/dashboard/model_grid_part_{t}.csv" for t in ["demand", "solar", "wind"]]
if all(os.path.exists(p) for p in parts):
    grid = pd.concat([pd.read_csv(p) for p in parts])
    grid = grid.rename(columns={"FeatureSet": "Feature set", "R2": "R²", "Features": "Number of features"})
    grid["Target"] = grid["Target"].str.capitalize()
    grid.drop(columns=["Params"]).round({"MAE": 2, "RMSE": 2, "R²": 4}).to_csv("../data/dashboard/model_grid.csv", index=False)
    grid.round({"MAE": 2, "RMSE": 2, "R²": 4}).to_csv("../data/dashboard/model_grid_with_params.csv", index=False)
