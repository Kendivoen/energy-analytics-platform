# Energy Analytics Platform

**Live dashboard:** https://germany-energy-analytics-platform.streamlit.app/

An end-to-end energy analytics project that combines machine learning forecasting, renewable energy analysis, sustainability assessment, and interactive dashboards to evaluate Germany's electricity system from 2015–2020.

The platform demonstrates a complete data science workflow, from data collection and preprocessing through forecasting model development, carbon impact assessment, model evaluation, and dashboard deployment.

## Key Features

- Electricity Demand Forecasting
- Solar Generation Forecasting
- Wind Generation Forecasting
- Carbon Impact Assessment
- Machine Learning Model Evaluation
- Interactive Streamlit Dashboard
- Sustainability Analytics

## Dashboard Preview

### Home Dashboard

![Dashboard Home](docs/images/dashboard_home.png)

## Project Objectives

1. Forecast electricity demand using machine learning models.
2. Predict renewable energy generation from solar and wind resources.
3. Quantify carbon emissions avoided through renewable electricity generation.
4. Compare forecasting model performance.
5. Develop an interactive analytics dashboard for energy and sustainability insights.

## Project Workflow

The project follows a complete end-to-end energy analytics workflow:

```text
Data Collection
        ↓
Data Cleaning
        ↓
Exploratory Data Analysis
        ↓
Feature Engineering
        ↓
Demand Forecasting
        ↓
Solar Generation Forecasting
        ↓
Wind Generation Forecasting
        ↓
Carbon Impact Analysis
        ↓
Model Evaluation
        ↓
Dashboard Development
```

## Technology Stack

### Data Processing & Analysis

- Python
- Pandas
- NumPy

### Machine Learning

- Linear Regression
- Random Forest
- XGBoost
- Scikit-Learn
- Walk-Forward Validation
- Feature Engineering

### Visualization

- Matplotlib
- Streamlit

### Development Tools

- Jupyter Notebook
- Git
- GitHub
- VS Code

## Dataset Description

The project combines electricity system and weather datasets for Germany covering the period:

**January 2015 – September 2020**

### Electricity Data

Key variables include:

- Electricity demand
- Solar generation
- Wind generation
- Solar installed capacity
- Wind installed capacity
- Day-ahead electricity prices

### Weather Data

Weather variables were collected for major German cities and include:

- Temperature
- Humidity
- Cloud cover
- Wind speed
- Precipitation

These datasets were merged and processed to create forecasting-ready machine learning datasets.

## Repository Structure

```text
energy-analytics-platform/
│
├── app.py
├── requirements.txt
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── dashboard/
│
├── docs/
│   ├── dataset_mapping.md
│   └── images/
│
├── models/
│   ├── demand_forecasting/
│   ├── solar_generation/
│   └── wind_generation/
│
├── notebooks/
│   ├── 01_data_collection.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_exploratory_data_analysis.ipynb
│   ├── 04_feature_engineering.ipynb
│   ├── 05_demand_forecasting.ipynb
│   ├── 06_walk_forward_validation.ipynb
│   ├── 07_solar_generation_forecasting.ipynb
│   ├── 08_wind_generation_forecasting.ipynb
│   ├── 09_carbon_impact_analysis.ipynb
│   ├── 10_model_evaluation.ipynb
│   └── 11_dashboard_preparation.ipynb
│
├── pages/
│   ├── 1_Forecasting.py
│   ├── 2_Carbon_Impact.py
│   └── 3_Project_Insights.py
```

# Results and Key Findings

## Forecasting Performance

The final forecasting models achieved strong predictive performance across demand, solar generation, and wind generation forecasting tasks. All models are evaluated on a chronological 80/20 split.

| Forecasting Task | Selected Model | MAE | RMSE | R² |
|-----------------|----------------|------:|------:|------:|
| Electricity Demand | XGBoost | 525.61 | 701.52 | 0.9949 |
| Solar Generation | Random Forest | 226.56 | 442.26 | 0.9969 |
| Wind Generation | Linear Regression | 760.81 | 1044.28 | 0.9901 |

The selected model is the one with the lowest MAE on the final one-hour-ahead inputs in the like-for-like comparison below. The differences between the three models are small, so this is a ranking within a close field, not a clear win.

### How to Read These Results

All three are strict one-hour-ahead forecasts, evaluated on a chronological 80/20 split (the last 20% of the hours is the test set). They use only information known before the hour being predicted: calendar features, installed capacity, load history and, for solar and wind, the output of earlier hours. None uses weather or generation measured in the target hour. The strongest input in each model is the previous hour's value of the target, so the scores reflect short-term persistence, not day-ahead forecasting skill. Nowcast variants that add same-hour measurements are reported alongside in the demand, solar and wind notebooks (demand MAE 495.49, R² 0.9955; solar MAE 235.60, R² 0.9966; wind MAE 717.80, R² 0.9911).

## Like-for-like Model Comparison

`scripts/model_grid.py` tests Linear Regression, Random Forest and XGBoost on identical inputs, the same chronological 80/20 split and the same test period. Random Forest and XGBoost get the same tuning effort (6 random settings, 3-fold time-series cross-validation). The dashboard shows the full tables and charts; the results are in `data/dashboard/model_grid.csv`.

MAE in MW on the final one-hour-ahead inputs:

| Target | Linear Regression | Random Forest | XGBoost |
|---|---|---|---|
| Demand | 1244.15 | 526.23 | 525.61 |
| Solar | 348.33 | 226.56 | 234.28 |
| Wind | 760.81 | 775.10 | 768.55 |

What this shows:

- The inputs matter much more than the model. Solar MAE falls from about 1750 (calendar and capacity only) or about 900 (same-hour weather, no history) to about 230 when recent output and sun position are added. Wind MAE falls from about 7300 to about 770 when recent wind output is added.
- Once the inputs are good, Random Forest and XGBoost perform almost the same, within about 4%, and the winner changes by target.
- For wind, a plain Linear Regression matches the tree models, because the next hour is mostly the previous hour.
- Adding same-hour measurements (nowcast) lowers MAE by about 6% for demand and 7% for wind with XGBoost, and does not help solar.

## Demand Forecasting

![Demand model comparison tables](docs/images/forecasting_demand_tables.png)

![Demand model comparison chart](docs/images/forecasting_demand_chart.png)

Key observations:

- Feature engineering significantly improved forecasting performance.
- Lag features and temporal features captured daily and weekly demand patterns.
- XGBoost (one-hour-ahead) was selected as the final model. A nowcast version that adds the target hour's weather and solar and wind generation is only about 6% more accurate (MAE 491.95 vs 525.61), so most of the accuracy comes from load history.
- Walk-forward validation (test years 2018, 2019 and 2020) gave an average MAE of 572.59 and an average R² of 0.9939.

### Forecast Setup

- The target is hourly actual electricity load. The final model is a one-hour-ahead forecast: the strongest input is the previous hour's actual load. Inputs are load lags (1, 24, 168 hours), the mean of the previous 24 hours, calendar features and installed capacity.
- A persistence baseline (predict the previous hour's load) reaches MAE 1,877.82 and R² 0.9374. The selected model reduces MAE by about 72% relative to it.
- Two data-leakage problems were found and fixed: `renewable_share_pct` (renewable generation divided by actual load) contains the target and is excluded, and the 24-hour rolling mean originally included the current hour's load, so it now covers only the previous 24 hours.
- Weather and solar and wind generation of the target hour were used in earlier versions. They are now used only in a separate nowcast comparison.

## Solar Generation Forecasting

![Solar model comparison tables](docs/images/forecasting_solar_tables.png)

![Solar model comparison chart](docs/images/forecasting_solar_chart.png)

Key observations:

- The final solar model is a strict one-hour-ahead forecast. It uses solar position (sun elevation computed from date, time and latitude), calendar variables and the solar output of the previous hours (1, 2, 24 and 168 hours back). It uses no weather or other measurements from the target hour.
- Compared with the earlier model that used same-hour weather and a random split, the honest chronological result is: MAE 226.56, RMSE 442.26, R² 0.9969 (Random Forest). Before the rework the notebook reported R² 0.9804 from a random split with same-hour weather inputs, which was too optimistic.
- Previous-hour solar output is by far the strongest predictor (permutation importance).
- A nowcast that adds the target hour's weather, load and wind generation does not improve the result (MAE 236.84 vs 234.28 for XGBoost, 232.94 vs 226.56 for Random Forest).
- Day-ahead limitation: without recent output, solar R² is 0.888 with no weather information and 0.962 if the target hour's weather were known perfectly (an upper bound for what a weather forecast could add). A real day-ahead system would use archived numerical weather prediction forecasts, which is listed as future work.
- Random Forest and XGBoost are within about 4% of each other when given the same inputs and tuning effort.

## Wind Generation Forecasting

![Wind model comparison tables](docs/images/forecasting_wind_tables.png)

![Wind model comparison chart](docs/images/forecasting_wind_chart.png)

Key observations:

- Wind lag features were the most influential predictors.
- Previous-hour wind generation strongly improved forecast accuracy.
- Wind forecasting is a strict one-hour-ahead forecast and reached R² 0.9901 after wind lag features were added. With calendar and capacity inputs only, the best model reaches R² 0.23.
- Without `wind_lag_1`, R² falls to about 0.72.
- A plain Linear Regression matches Random Forest and XGBoost on these inputs, so a simple model is enough.
- A nowcast that adds the target hour's weather, load and solar generation improves MAE by about 7% with XGBoost (714.87 vs 768.55).

# Carbon Impact Analysis

The project quantified the environmental benefits of renewable electricity generation by estimating the carbon emissions avoided through solar and wind power generation.

## Key Sustainability Metrics

| Metric | Value |
|----------|----------:|
| Total Renewable CO₂ Avoided (estimate) | 373.2 Million Tonnes |
| Solar Contribution | 28.3% |
| Wind Contribution | 71.7% |
| Study Period | January 2015 – September 2020 |

### Method and Limitations

Avoided emissions are estimated as hourly solar and wind generation (MWh) multiplied by the average CO₂ emission factor of the German electricity mix for that year, from the German Environment Agency (Umweltbundesamt): 529, 524, 490, 473, 409 and 365 kg CO₂/MWh for 2015 to 2020 (UBA, Climate Change 16/2026, Tabelle 2). A single constant factor would overstate the later years because the grid became less carbon-intensive. The figure is an estimate. It assumes each MWh of renewable electricity displaces electricity at the average grid intensity, whereas the true effect depends on which plants (mostly coal and gas) are displaced hour by hour. Using the lowest or highest yearly factor for all years would give about 296 or 430 million tonnes.

## Carbon Impact Dashboard

### Carbon Impact KPIs

![Carbon Impact KPIs](docs/images/carbon_impact_kpis.png)

### Annual Renewable Carbon Impact

![Annual Carbon Impact](docs/images/carbon_impact_annual.png)

### Seasonal Renewable Carbon Impact

![Seasonal Carbon Impact](docs/images/carbon_impact_seasonal.png)

### Monthly Renewable Carbon Impact

![Monthly Carbon Impact](docs/images/carbon_impact_monthly.png)

## Key Findings

- Wind generation contributed the majority of avoided carbon emissions.
- Renewable electricity generation avoided an estimated 373.2 million tonnes of CO₂ during the study period (plausible range about 296 to 430 million tonnes depending on the emission factor assumed).
- Solar and wind generation exhibited complementary seasonal patterns.
- Annual avoided emissions rose from 59.2 million tonnes in 2015 to 70.9 million tonnes in 2018, then fell slightly in 2019 as the German grid became less carbon-intensive. 2020 covers only January to September.

# Interactive Dashboard

The project includes a multi-page Streamlit dashboard that enables interactive exploration of forecasting results and sustainability metrics.

### Dashboard Pages

- Home Dashboard
- Forecasting Analytics
- Carbon Impact Assessment
- Project Insights

### Project Insights Page

![Feature engineering](docs/images/project_insights_1_feature_engineering.png)

![Solar and wind behave differently](docs/images/project_insights_2_solar_vs_wind.png)

![Carbon benefits and seasonal patterns](docs/images/project_insights_3_carbon_and_seasons.png)

![Project outcome](docs/images/project_insights_4_outcome.png)

### Dashboard Capabilities

- Compare forecasting model performance
- Explore renewable generation trends
- Evaluate carbon impact metrics
- Review project findings and analytical insights
- Navigate results through an interactive web interface

The dashboard was developed using Streamlit and serves as the final visualization layer of the energy analytics workflow.

# Future Enhancements

Potential future developments include:

- Electricity price forecasting
- Long-term renewable generation forecasting
- Scenario analysis for future energy systems
- Interactive geospatial energy visualizations
- Real-time energy data integration
- Day-ahead forecasting using weather forecasts instead of same-hour actuals

# Installation

## Clone Repository

```bash
git clone https://github.com/Kendivoen/energy-analytics-platform.git

cd energy-analytics-platform
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Launch Dashboard

```bash
streamlit run app.py
```

# Author

**Kelvin Nosakhare Eguavoen**

PhD Researcher in Energy Research  
Indian Institute of Science (IISc), Bangalore

### Areas of Interest

- Energy Analytics
- Renewable Energy Systems
- Sustainability Analytics
- Machine Learning
- Energy Transition
- Data Science for Sustainability

---

If you found this project interesting, feel free to connect, provide feedback, or explore the repository.
