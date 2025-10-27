"""
Configuration management for the project
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Project paths
PROJECT_ROOT = Path(__file__).parent.parent.parent
DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
MODELS_DIR = PROJECT_ROOT / "models"
LOGS_DIR = PROJECT_ROOT / "logs"

# Create directories if they don't exist
for directory in [RAW_DATA_DIR, PROCESSED_DATA_DIR, MODELS_DIR, LOGS_DIR]:
    directory.mkdir(parents=True, exist_ok=True)

# Databricks configuration
DATABRICKS_HOST = os.getenv("DATABRICKS_HOST", "")
DATABRICKS_TOKEN = os.getenv("DATABRICKS_TOKEN", "")

# MLflow configuration
MLFLOW_TRACKING_URI = os.getenv("MLFLOW_TRACKING_URI", "databricks")
MLFLOW_EXPERIMENT_NAME = os.getenv("MLFLOW_EXPERIMENT_NAME", "/Users/default/used-car-price-prediction")
MLFLOW_MODEL_NAME = os.getenv("MLFLOW_MODEL_NAME", "used_car_price_predictor")

# Model configuration
MODEL_VERSION = os.getenv("MODEL_VERSION", "1.0.0")
MODEL_STAGE = os.getenv("MODEL_STAGE", "Production")
MODEL_PORT = int(os.getenv("MODEL_PORT", "5000"))
API_HOST = os.getenv("API_HOST", "0.0.0.0")

# Training configuration
RANDOM_STATE = 42
TEST_SIZE = 0.2
VALIDATION_SIZE = 0.1

# Feature columns for Used Car dataset
FEATURE_COLUMNS = [
    'year', 'km_driven', 'fuel', 'seller_type', 
    'transmission', 'owner', 'mileage', 'engine', 
    'max_power', 'seats'
]

TARGET_COLUMN = 'selling_price'

# Categorical features
CATEGORICAL_FEATURES = ['fuel', 'seller_type', 'transmission', 'owner']

# Numerical features
NUMERICAL_FEATURES = ['year', 'km_driven', 'mileage', 'engine', 'max_power', 'seats']

# Model hyperparameters
MODEL_PARAMS = {
    'random_forest': {
        'n_estimators': 100,
        'max_depth': 15,
        'min_samples_split': 5,
        'min_samples_leaf': 2,
        'random_state': RANDOM_STATE,
        'n_jobs': -1
    },
    'xgboost': {
        'n_estimators': 100,
        'max_depth': 8,
        'learning_rate': 0.1,
        'subsample': 0.8,
        'colsample_bytree': 0.8,
        'random_state': RANDOM_STATE
    },
    'lightgbm': {
        'n_estimators': 100,
        'max_depth': 8,
        'learning_rate': 0.1,
        'num_leaves': 31,
        'random_state': RANDOM_STATE
    }
}

# Logging configuration
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

# Environment
ENVIRONMENT = os.getenv("ENVIRONMENT", "development")
DEBUG = os.getenv("DEBUG", "False").lower() == "true"
