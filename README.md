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

![Dashboard Home](docs/images/dashboard_home.JPG)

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
| Electricity Demand | Reduced XGBoost | 531.28 | 706.84 | 0.9948 |
| Solar Generation | Enhanced XGBoost | 517.84 | 964.22 | 0.9804 |
| Wind Generation | Enhanced XGBoost | 786.76 | 1038.13 | 0.9902 |

### Notable Observation

For wind generation forecasting, the Enhanced Linear Regression model achieved the best overall performance (R² = 0.9903). However, Enhanced XGBoost was selected as the final dashboard model to maintain consistency across the forecasting framework.

## Demand Forecasting

![Demand Forecasting](docs/images/forecasting_demand.JPG)

Key observations:

- Feature engineering significantly improved forecasting performance.
- Lag features and temporal features captured daily and weekly demand patterns.
- Reduced XGBoost (20 inputs) was selected for its balance of accuracy and simplicity. The full XGBoost model (24 inputs) is marginally more accurate (MAE 515.32, R² 0.9951).
- Walk-forward validation (test years 2018, 2019 and 2020) gave an average MAE of 517.74 and an average R² of 0.9947.

### Forecast Setup

- The target is hourly actual electricity load. The models are one-hour-ahead forecasts: the strongest input is the previous hour's actual load.
- Weather and generation inputs are same-hour actual values, not forecasts, so the results describe a short-term nowcast rather than a day-ahead forecast.
- A persistence baseline (predict the previous hour's load) reaches MAE 1,877.82 and R² 0.9374. The selected model reduces MAE by about 72% relative to it.
- A feature computed from the target (renewable generation divided by actual load) is excluded from the demand models.

## Solar Generation Forecasting

![Solar Forecasting](docs/images/forecasting_solar.JPG)

Key observations:

- Solar generation showed strong dependence on temporal and weather-related features.
- Cloud cover, temperature, and seasonal effects influenced generation patterns.
- Enhanced XGBoost delivered the best forecasting performance.

## Wind Generation Forecasting

![Wind Forecasting](docs/images/forecasting_wind.JPG)

Key observations:

- Wind lag features were the most influential predictors.
- Previous-hour wind generation strongly improved forecast accuracy.
- Wind forecasting achieved R² values above 0.99 after feature engineering.

# Carbon Impact Analysis

The project quantified the environmental benefits of renewable electricity generation by estimating the carbon emissions avoided through solar and wind power generation.

## Key Sustainability Metrics

| Metric | Value |
|----------|----------:|
| Total Renewable CO₂ Avoided | 385.7 Million Tonnes |
| Solar Contribution | 28.3% |
| Wind Contribution | 71.7% |
| Study Period | January 2015 – September 2020 |

## Carbon Impact Dashboard

### Carbon Impact KPIs

![Carbon Impact KPIs](docs/images/carbon_impact_kpis.JPG)

### Annual Renewable Carbon Impact

![Annual Carbon Impact](docs/images/carbon_impact_annual.JPG)

### Seasonal Renewable Carbon Impact

![Seasonal Carbon Impact](docs/images/carbon_impact_seasonal.JPG)

### Monthly Renewable Carbon Impact

![Monthly Carbon Impact](docs/images/carbon_impact_monthly.JPG)

## Key Findings

- Wind generation contributed the majority of avoided carbon emissions.
- Renewable electricity generation avoided approximately 385.7 million tonnes of CO₂ during the study period.
- Solar and wind generation exhibited complementary seasonal patterns.
- Renewable generation expanded significantly between 2015 and 2020, increasing sustainability benefits over time.

# Interactive Dashboard

The project includes a multi-page Streamlit dashboard that enables interactive exploration of forecasting results and sustainability metrics.

### Dashboard Pages

- Home Dashboard
- Forecasting Analytics
- Carbon Impact Assessment
- Project Insights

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
