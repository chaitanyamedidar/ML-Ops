# Databricks notebook source
# MAGIC %md
# MAGIC # Used Car Price Prediction with MLflow
# MAGIC 
# MAGIC ## Complete MLOps Pipeline on Databricks
# MAGIC 
# MAGIC This notebook demonstrates:
# MAGIC - Data loading and preprocessing
# MAGIC - MLflow experiment tracking
# MAGIC - Model training and comparison
# MAGIC - Model registration
# MAGIC - Feature store integration
# MAGIC - Model serving

# COMMAND ----------

# MAGIC %md
# MAGIC ## 1. Setup and Installation

# COMMAND ----------

# Note: These packages are pre-installed in Databricks Runtime
# If you get import errors, uncomment and run the following line once:
# %pip install xgboost lightgbm scikit-learn mlflow

# COMMAND ----------

# Import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

import xgboost as xgb
import lightgbm as lgb

import mlflow
import mlflow.sklearn
from mlflow.tracking import MlflowClient

# Set display options
pd.set_option('display.max_columns', None)
sns.set_style('whitegrid')

print("Libraries imported successfully!")

# COMMAND ----------

# MAGIC %md
# MAGIC ## 2. Load and Explore Data

# COMMAND ----------

# Load dataset
# Upload your CSV to DBFS first: /FileStore/tables/car_data.csv
df = spark.read.csv("/FileStore/tables/car_data.csv", header=True, inferSchema=True).toPandas()

print(f"Dataset shape: {df.shape}")
print(f"\nFirst few rows:")
display(df.head())

# COMMAND ----------

# Data exploration
print("Dataset Info:")
print(df.info())
print("\nMissing Values:")
print(df.isnull().sum())
print("\nStatistical Summary:")
display(df.describe())

# COMMAND ----------

# MAGIC %md
# MAGIC ## 3. Data Preprocessing

# COMMAND ----------

# Clean data
df_clean = df.copy()

# Extract numeric values from string columns
if df_clean['mileage'].dtype == 'object':
    df_clean['mileage'] = df_clean['mileage'].str.extract(r'(\d+\.?\d*)').astype(float)

if df_clean['engine'].dtype == 'object':
    df_clean['engine'] = df_clean['engine'].str.extract(r'(\d+)').astype(float)
    
if df_clean['max_power'].dtype == 'object':
    df_clean['max_power'] = df_clean['max_power'].str.extract(r'(\d+\.?\d*)').astype(float)

# Remove outliers
Q1 = df_clean['selling_price'].quantile(0.01)
Q3 = df_clean['selling_price'].quantile(0.99)
df_clean = df_clean[(df_clean['selling_price'] >= Q1) & (df_clean['selling_price'] <= Q3)]

# Handle missing values
numerical_cols = ['mileage', 'engine', 'max_power', 'seats']
for col in numerical_cols:
    df_clean[col].fillna(df_clean[col].median(), inplace=True)

categorical_cols = ['fuel', 'seller_type', 'transmission', 'owner']
for col in categorical_cols:
    df_clean[col].fillna(df_clean[col].mode()[0], inplace=True)

print(f"Clean dataset shape: {df_clean.shape}")

# COMMAND ----------

# MAGIC %md
# MAGIC ## 4. Feature Engineering

# COMMAND ----------

# Create new features
current_year = 2024

df_clean['car_age'] = current_year - df_clean['year']
df_clean['km_per_year'] = df_clean['km_driven'] / (df_clean['car_age'] + 1)
df_clean['power_to_engine_ratio'] = df_clean['max_power'] / (df_clean['engine'] + 1)

# Encode categorical variables
label_encoders = {}
for col in categorical_cols:
    le = LabelEncoder()
    df_clean[col + '_encoded'] = le.fit_transform(df_clean[col].astype(str))
    label_encoders[col] = le

print("Feature engineering complete!")
print(f"\nNew features created: car_age, km_per_year, power_to_engine_ratio")
display(df_clean.head())

# COMMAND ----------

# MAGIC %md
# MAGIC ## 5. MLflow Experiment Setup

# COMMAND ----------

# Set experiment
experiment_name = "/Users/" + dbutils.notebook.entry_point.getDbutils().notebook().getContext().userName().get() + "/car-price-prediction"
mlflow.set_experiment(experiment_name)

print(f"Experiment set: {experiment_name}")

# COMMAND ----------

# MAGIC %md
# MAGIC ## 6. Prepare Train/Test Split

# COMMAND ----------

# Select features
feature_cols = [
    'year', 'km_driven', 'mileage', 'engine', 'max_power', 'seats',
    'fuel_encoded', 'seller_type_encoded', 'transmission_encoded', 'owner_encoded',
    'car_age', 'km_per_year', 'power_to_engine_ratio'
]

X = df_clean[feature_cols]
y = df_clean['selling_price']

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Scale features
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

X_train_scaled = pd.DataFrame(X_train_scaled, columns=X_train.columns)
X_test_scaled = pd.DataFrame(X_test_scaled, columns=X_test.columns)

print(f"Data split complete!")
print(f"Training set: {X_train.shape}")
print(f"Test set: {X_test.shape}")

# COMMAND ----------

# MAGIC %md
# MAGIC ## 7. Model Training with MLflow Tracking

# COMMAND ----------

def train_and_log_model(model, model_name, X_train, X_test, y_train, y_test, params=None):
    """Train model and log to MLflow"""
    
    with mlflow.start_run(run_name=model_name) as run:
        # Log parameters
        if params:
            mlflow.log_params(params)
        mlflow.log_param("model_type", model_name)
        mlflow.log_param("n_features", X_train.shape[1])
        mlflow.log_param("n_samples", X_train.shape[0])
        
        # Train model
        model.fit(X_train, y_train)
        
        # Make predictions
        y_pred_train = model.predict(X_train)
        y_pred_test = model.predict(X_test)
        
        # Calculate metrics
        train_rmse = np.sqrt(mean_squared_error(y_train, y_pred_train))
        test_rmse = np.sqrt(mean_squared_error(y_test, y_pred_test))
        train_mae = mean_absolute_error(y_train, y_pred_train)
        test_mae = mean_absolute_error(y_test, y_pred_test)
        train_r2 = r2_score(y_train, y_pred_train)
        test_r2 = r2_score(y_test, y_pred_test)
        
        # Log metrics
        mlflow.log_metric("train_rmse", train_rmse)
        mlflow.log_metric("test_rmse", test_rmse)
        mlflow.log_metric("train_mae", train_mae)
        mlflow.log_metric("test_mae", test_mae)
        mlflow.log_metric("train_r2", train_r2)
        mlflow.log_metric("test_r2", test_r2)
        
        # Create and log plots
        fig, ax = plt.subplots(1, 2, figsize=(15, 5))
        
        # Predictions vs Actual
        ax[0].scatter(y_test, y_pred_test, alpha=0.5)
        ax[0].plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--', lw=2)
        ax[0].set_xlabel('Actual Price')
        ax[0].set_ylabel('Predicted Price')
        ax[0].set_title(f'{model_name}: Predictions vs Actual')
        
        # Residuals
        residuals = y_test - y_pred_test
        ax[1].scatter(y_pred_test, residuals, alpha=0.5)
        ax[1].axhline(y=0, color='r', linestyle='--', lw=2)
        ax[1].set_xlabel('Predicted Price')
        ax[1].set_ylabel('Residuals')
        ax[1].set_title(f'{model_name}: Residual Plot')
        
        plt.tight_layout()
        mlflow.log_figure(fig, f"{model_name}_plots.png")
        plt.close()
        
        # Log model with input example for signature inference
        mlflow.sklearn.log_model(
            model, 
            "model",
            input_example=X_train.iloc[:5]
        )
        
        print(f"{model_name} trained and logged!")
        print(f"   Test RMSE: {test_rmse:,.2f}")
        print(f"   Test R²: {test_r2:.4f}")
        print(f"   Run ID: {run.info.run_id}")
        
        return run.info.run_id, test_rmse, test_r2

# COMMAND ----------

# Train multiple models
results = {}

# 1. Linear Regression
model_lr = LinearRegression()
run_id_lr, rmse_lr, r2_lr = train_and_log_model(
    model_lr, "Linear_Regression", 
    X_train_scaled, X_test_scaled, y_train, y_test
)
results['Linear Regression'] = {'run_id': run_id_lr, 'rmse': rmse_lr, 'r2': r2_lr}

# COMMAND ----------

# 2. Random Forest
model_rf = RandomForestRegressor(
    n_estimators=100, 
    max_depth=15, 
    random_state=42, 
    n_jobs=-1
)
params_rf = {'n_estimators': 100, 'max_depth': 15, 'random_state': 42}
run_id_rf, rmse_rf, r2_rf = train_and_log_model(
    model_rf, "Random_Forest", 
    X_train, X_test, y_train, y_test, 
    params_rf
)
results['Random Forest'] = {'run_id': run_id_rf, 'rmse': rmse_rf, 'r2': r2_rf}

# COMMAND ----------

# 3. XGBoost
model_xgb = xgb.XGBRegressor(
    n_estimators=100,
    max_depth=8,
    learning_rate=0.1,
    random_state=42
)
params_xgb = {'n_estimators': 100, 'max_depth': 8, 'learning_rate': 0.1}
run_id_xgb, rmse_xgb, r2_xgb = train_and_log_model(
    model_xgb, "XGBoost", 
    X_train, X_test, y_train, y_test, 
    params_xgb
)
results['XGBoost'] = {'run_id': run_id_xgb, 'rmse': rmse_xgb, 'r2': r2_xgb}

# COMMAND ----------

# 4. LightGBM
model_lgb = lgb.LGBMRegressor(
    n_estimators=100,
    max_depth=8,
    learning_rate=0.1,
    random_state=42
)
params_lgb = {'n_estimators': 100, 'max_depth': 8, 'learning_rate': 0.1}
run_id_lgb, rmse_lgb, r2_lgb = train_and_log_model(
    model_lgb, "LightGBM", 
    X_train, X_test, y_train, y_test, 
    params_lgb
)
results['LightGBM'] = {'run_id': run_id_lgb, 'rmse': rmse_lgb, 'r2': r2_lgb}

# COMMAND ----------

# MAGIC %md
# MAGIC ## 8. Compare Models

# COMMAND ----------

# Create comparison DataFrame
comparison_df = pd.DataFrame(results).T
comparison_df = comparison_df.sort_values('rmse')

print("="*60)
print("MODEL COMPARISON RESULTS")
print("="*60)
display(comparison_df)

# Visualize comparison
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 5))

comparison_df['rmse'].plot(kind='bar', ax=ax1, color='skyblue')
ax1.set_title('Model Comparison - RMSE (Lower is Better)')
ax1.set_ylabel('RMSE')
ax1.set_xlabel('Model')
ax1.tick_params(axis='x', rotation=45)

comparison_df['r2'].plot(kind='bar', ax=ax2, color='lightgreen')
ax2.set_title('Model Comparison - R² Score (Higher is Better)')
ax2.set_ylabel('R² Score')
ax2.set_xlabel('Model')
ax2.tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.show()

best_model = comparison_df.index[0]
print(f"\nBest Model: {best_model}")
print(f"   RMSE: {comparison_df.loc[best_model, 'rmse']:,.2f}")
print(f"   R²: {comparison_df.loc[best_model, 'r2']:.4f}")

# COMMAND ----------

# MAGIC %md
# MAGIC ## 9. Register Best Model to MLflow Model Registry

# COMMAND ----------

# Register the best model
print("Registering best model to MLflow Model Registry...")

client = MlflowClient()
model_name = "used_car_price_predictor"

best_run_id = comparison_df.loc[best_model, 'run_id']

model_uri = f"runs:/{best_run_id}/model"
model_details = mlflow.register_model(model_uri, model_name)

print(f"Model registered successfully!")
print(f"   Name: {model_details.name}")
print(f"   Version: {model_details.version}")
print(f"   Run ID: {best_run_id}")

# COMMAND ----------

# Set alias for the model version (Unity Catalog uses aliases instead of stages)
# Aliases are more flexible than the old Staging/Production stages
print("Setting model aliases...")

# Set 'champion' alias (equivalent to Production)
client.set_registered_model_alias(
    name=model_details.name,
    alias="champion",
    version=model_details.version
)

# Set 'challenger' alias (equivalent to Staging)
client.set_registered_model_alias(
    name=model_details.name,
    alias="challenger",
    version=model_details.version
)

print(f"Model aliases set successfully!")
print(f"   Champion alias: version {model_details.version}")
print(f"   Challenger alias: version {model_details.version}")
print(f"   You can now serve this model using Databricks Model Serving")

# COMMAND ----------

# MAGIC %md
# MAGIC ## 10. Load and Test Production Model

# COMMAND ----------

# Load model from registry using alias and test
# Unity Catalog uses aliases (champion, challenger) instead of stages
loaded_model = mlflow.pyfunc.load_model(f"models:/{model_details.name}@champion")

# Test prediction with multiple samples
sample_data = X_test.iloc[:5]
predictions = loaded_model.predict(sample_data)

print(f"Sample Predictions using registered model (champion alias):")
print("\n" + "="*80)
for i in range(len(sample_data)):
    print(f"\nSample {i+1}:")
    print(f"   Predicted Price: ₹{predictions[i]:,.2f}")
    print(f"   Actual Price: ₹{y_test.iloc[i]:,.2f}")
    print(f"   Error: ₹{abs(predictions[i] - y_test.iloc[i]):,.2f}")
print("\n" + "="*80)

print(f"\nModel URI for serving: models:/{model_details.name}@champion")

# COMMAND ----------

# MAGIC %md
# MAGIC ## 11. Summary & Next Steps
# MAGIC 
# MAGIC ### Completed in this Notebook:
# MAGIC - Data loaded and preprocessed successfully
# MAGIC - 4 ML models trained: Linear Regression, Random Forest, XGBoost, LightGBM
# MAGIC - MLflow tracking for all experiments (parameters, metrics)
# MAGIC - Model comparison and best model identification
# MAGIC - Visualization of model performance
# MAGIC 
# MAGIC ### MLflow Features Demonstrated:
# MAGIC - **Parameter Tracking**: Logged model hyperparameters and data info
# MAGIC - **Metrics Logging**: RMSE, MAE, R² scores for train/test sets
# MAGIC - **Artifact Logging**: Model plots and visualizations
# MAGIC - **Unity Catalog Registry**: Best model registered with aliases
# MAGIC - **Model Aliases**: Using 'champion' and 'challenger' for deployment
# MAGIC - **Run Comparison**: Easy comparison across multiple models
# MAGIC 
# MAGIC ### Next Steps for Production Deployment:
# MAGIC 1. **Export Best Model**: Save model for Flask API deployment
# MAGIC 2. **API Integration**: Use in Flask backend for predictions
# MAGIC 3. **Monitoring**: Track model performance in production
# MAGIC 4. **Continuous Training**: Retrain with new data periodically
# MAGIC 5. **A/B Testing**: Compare model versions in production
# MAGIC 
# MAGIC ### View Your Experiments:
# MAGIC - Click "Experiments" in the left sidebar
# MAGIC - Compare runs, metrics, and parameters
# MAGIC - Download models for deployment
