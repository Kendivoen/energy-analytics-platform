import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Forecasting Results",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Forecasting Model Performance")

st.markdown("""
Three models are compared for electricity demand, solar generation and wind generation:
Linear Regression, Random Forest and XGBoost.

Every model in a table is tested on **the same inputs, the same chronological 80/20 split and the
same test period**. Random Forest and XGBoost get the same tuning effort (6 random settings, 3-fold
time-series cross-validation). Linear Regression has no settings to tune. Only the inputs change
between columns, so the differences show how much comes from the model and how much from the inputs.
""")

grid = pd.read_csv("data/dashboard/model_grid.csv")

FINAL = "One-hour-ahead (final)"
NOWCAST = "Nowcast (same-hour inputs added)"
ORDER = [
    "Calendar and capacity only (no history, no same-hour)",
    "Same-hour inputs, no history",
    FINAL,
    NOWCAST,
]
MODELS = ["Linear Regression", "Random Forest", "XGBoost"]

# Short names for tables and charts (full descriptions are in the expander at the bottom)
SHORT = {
    ORDER[0]: "Calendar and capacity only",
    ORDER[1]: "Same-hour inputs, no history",
    FINAL: "One-hour-ahead (final)",
    NOWCAST: "Nowcast",
}

INPUT_TEXT = {
    "Calendar and capacity only (no history, no same-hour)":
        "time of day, season and installed capacity only",
    "Same-hour inputs, no history":
        "weather and other measurements from the same hour, but no earlier output",
    FINAL:
        "only information known before the hour: calendar, capacity, earlier hours' values "
        "and, for solar, sun position",
    NOWCAST:
        "the final inputs plus measurements taken in the same hour (a nowcast, not a forecast)",
}

KEY_POINTS = {
    "Demand": "Random Forest and XGBoost are tied on the final inputs. Same-hour weather and "
              "generation lower the error by about 6% (nowcast).",
    "Solar": "Adding recent output and sun position cuts the error about four times, from about "
             "900 (same-hour weather) to about 230. Random Forest and XGBoost are within 4% "
             "of each other. Same-hour inputs add nothing.",
    "Wind": "Recent wind output is what matters: the error falls from about 7,300 to about 770. "
            "With those inputs a plain Linear Regression matches the tree models.",
}


def show_target(target):
    sub = grid[grid["Target"] == target]
    sets = [s for s in ORDER if s in sub["Feature set"].values]

    mae = sub.pivot(index="Model", columns="Feature set", values="MAE").loc[MODELS, sets]
    r2 = sub.pivot(index="Model", columns="Feature set", values="R²").loc[MODELS, sets]
    mae.columns = [SHORT[c] for c in sets]
    r2.columns = [SHORT[c] for c in sets]

    st.subheader(f"{target}: test error (MAE, lower is better)")
    st.dataframe(mae.style.format("{:,.1f}").highlight_min(axis=0, color="#d4edda"),
                 use_container_width=True)

    st.subheader(f"{target}: R² (higher is better)")
    st.dataframe(r2.style.format("{:.4f}").highlight_max(axis=0, color="#d4edda"),
                 use_container_width=True)

    fig, ax = plt.subplots(figsize=(10, 4.5))
    width = 0.27
    positions = range(len(sets))
    for k, model in enumerate(MODELS):
        bars = ax.bar([p + (k - 1) * width for p in positions], mae.loc[model], width, label=model)
        ax.bar_label(bars, labels=[f"{v:,.0f}" for v in mae.loc[model]], fontsize=7, padding=2)
    ax.set_xticks(list(positions))
    ax.set_xticklabels([SHORT[c].replace(" (", "\n(").replace(" only", "\nonly").replace(", no", ",\nno")
                        for c in sets], fontsize=9)
    ax.set_xlabel("Input set")
    ax.set_ylabel("MAE (MW)")
    ax.set_title(f"{target}: MAE by input set and model")
    ax.set_ylim(0, mae.values.max() * 1.12)
    ax.legend()
    st.pyplot(fig)

    final = sub[sub["Feature set"] == FINAL].sort_values("MAE").iloc[0]
    st.success(
        f"Lowest error on the final inputs: {final['Model']} "
        f"(MAE {final['MAE']:.2f}, R² {final['R²']:.4f})"
    )
    st.info(KEY_POINTS[target])


tab1, tab2, tab3 = st.tabs(["Demand", "Solar", "Wind"])
with tab1:
    show_target("Demand")
with tab2:
    show_target("Solar")
with tab3:
    show_target("Wind")

with st.expander("What the input sets mean"):
    for name in ORDER:
        st.markdown(f"**{name}**: {INPUT_TEXT[name]}")
    st.markdown(
        "The final models are one-hour-ahead forecasts. Their scores reflect short-term "
        "persistence, not day-ahead forecasting skill."
    )
