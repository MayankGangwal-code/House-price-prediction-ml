# House Price Prediction (Machine Learning Project)
## Overview

This project builds a machine learning model to predict house prices using the Ames Housing dataset. The goal is to analyze housing data, train different ML models, and deploy the best model using a Streamlit web application.

## Workflow

1. Data Cleaning
2. Exploratory Data Analysis (EDA)
3. Feature Selection
4. Train-Test Split
5. Baseline Model
6. Model Training (Linear Regression, Random Forest, XGBoost)
7. Model Evaluation and Comparison
8. Save Best Model
9. Deploy using Streamlit

## Models Used

* Baseline Model (Dummy Regressor)
* Linear Regression
* Random Forest
* XGBoost

## Best Model

Random Forest performed the best.

* **R² Score:** 0.876
* **RMSE:** 30796

## Project Structure

```
House-price-prediction
│
├── data
│   ├── train.csv
│   └── test.csv
│
├── model
│   └── house_price_model.pkl
│
├── notebooks
│   └── house_price_analysis.ipynb
│
├── src
│   └── app.py
│
├── requirements.txt
└── README.md
```

## Run the App

Install requirements:

```
pip install -r requirements.txt
```

Run the Streamlit app:

```
streamlit run src/app.py
```

## Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* XGBoost
* Streamlit
* Matplotlib
* Seaborn

## Outcome
An end-to-end machine learning system that predicts house prices and provides an interactive web interface for predictions.
