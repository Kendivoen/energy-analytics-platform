# ⚡ Energy Analytics Platform

An end-to-end energy analytics project that combines machine learning forecasting, renewable energy analysis, sustainability assessment, and interactive dashboards to evaluate Germany's electricity system from 2015–2020.

The platform demonstrates a complete data science workflow, from data collection and preprocessing through forecasting model development, carbon impact assessment, model evaluation, and dashboard deployment.

## Key Features

- 📈 Electricity Demand Forecasting
- ☀️ Solar Generation Forecasting
- 🌬️ Wind Generation Forecasting
- 🌍 Carbon Impact Assessment
- 🤖 Machine Learning Model Evaluation
- 📊 Interactive Streamlit Dashboard
- ♻️ Sustainability Analytics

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

- Scikit-Learn
- XGBoost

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
│
├── reports/
├── src/
└── tests/
```