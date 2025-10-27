"""
Data loading and preprocessing for Used Car Price dataset
"""
import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
import logging

from src.utils.config import (
    RAW_DATA_DIR, PROCESSED_DATA_DIR, 
    FEATURE_COLUMNS, TARGET_COLUMN,
    CATEGORICAL_FEATURES, NUMERICAL_FEATURES,
    RANDOM_STATE, TEST_SIZE
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class CarDataLoader:
    """Load and preprocess car price data"""
    
    def __init__(self, data_path=None):
        """
        Initialize data loader
        
        Args:
            data_path: Path to the CSV file. If None, looks in RAW_DATA_DIR
        """
        if data_path is None:
            # Look for CSV files in raw data directory
            csv_files = list(RAW_DATA_DIR.glob("*.csv"))
            if csv_files:
                self.data_path = csv_files[0]
            else:
                raise FileNotFoundError(f"No CSV files found in {RAW_DATA_DIR}")
        else:
            self.data_path = Path(data_path)
            
        self.label_encoders = {}
        self.scaler = StandardScaler()
        
    def load_raw_data(self):
        """Load raw data from CSV"""
        logger.info(f"Loading data from {self.data_path}")
        df = pd.read_csv(self.data_path)
        logger.info(f"Loaded {len(df)} rows and {len(df.columns)} columns")
        return df
    
    def clean_data(self, df):
        """Clean and preprocess the data"""
        logger.info("Cleaning data...")
        
        # Make a copy
        df = df.copy()
        
        # Remove duplicates
        df = df.drop_duplicates()
        
        # Handle missing values
        df = df.dropna(subset=[TARGET_COLUMN])
        
        # Remove outliers in target variable (optional)
        Q1 = df[TARGET_COLUMN].quantile(0.01)
        Q3 = df[TARGET_COLUMN].quantile(0.99)
        df = df[(df[TARGET_COLUMN] >= Q1) & (df[TARGET_COLUMN] <= Q3)]
        
        # Extract numeric values from string columns if needed
        if 'mileage' in df.columns and df['mileage'].dtype == 'object':
            df['mileage'] = df['mileage'].str.extract('(\d+\.?\d*)').astype(float)
        
        if 'engine' in df.columns and df['engine'].dtype == 'object':
            df['engine'] = df['engine'].str.extract('(\d+)').astype(float)
            
        if 'max_power' in df.columns and df['max_power'].dtype == 'object':
            df['max_power'] = df['max_power'].str.extract('(\d+\.?\d*)').astype(float)
        
        # Fill remaining missing values
        for col in NUMERICAL_FEATURES:
            if col in df.columns:
                df[col].fillna(df[col].median(), inplace=True)
        
        for col in CATEGORICAL_FEATURES:
            if col in df.columns:
                df[col].fillna(df[col].mode()[0], inplace=True)
        
        logger.info(f"Data cleaned. Remaining rows: {len(df)}")
        return df
    
    def feature_engineering(self, df):
        """Create new features"""
        logger.info("Creating new features...")
        
        df = df.copy()
        
        # Car age
        current_year = 2024
        if 'year' in df.columns:
            df['car_age'] = current_year - df['year']
        
        # Mileage per year
        if 'km_driven' in df.columns and 'car_age' in df.columns:
            df['km_per_year'] = df['km_driven'] / (df['car_age'] + 1)  # +1 to avoid division by zero
        
        # Power to weight ratio (if applicable)
        if 'max_power' in df.columns and 'engine' in df.columns:
            df['power_to_engine_ratio'] = df['max_power'] / (df['engine'] + 1)
        
        logger.info(f"Feature engineering complete. Total features: {len(df.columns)}")
        return df
    
    def encode_categorical(self, df, fit=True):
        """Encode categorical variables"""
        logger.info("Encoding categorical variables...")
        
        df = df.copy()
        
        for col in CATEGORICAL_FEATURES:
            if col in df.columns:
                if fit:
                    self.label_encoders[col] = LabelEncoder()
                    df[col] = self.label_encoders[col].fit_transform(df[col].astype(str))
                else:
                    df[col] = self.label_encoders[col].transform(df[col].astype(str))
        
        return df
    
    def scale_features(self, X, fit=True):
        """Scale numerical features"""
        logger.info("Scaling features...")
        
        if fit:
            X_scaled = self.scaler.fit_transform(X)
        else:
            X_scaled = self.scaler.transform(X)
        
        return pd.DataFrame(X_scaled, columns=X.columns, index=X.index)
    
    def prepare_data(self, test_size=TEST_SIZE, scale=True):
        """
        Complete data preparation pipeline
        
        Returns:
            X_train, X_test, y_train, y_test
        """
        # Load and clean
        df = self.load_raw_data()
        df = self.clean_data(df)
        df = self.feature_engineering(df)
        
        # Encode categorical
        df = self.encode_categorical(df, fit=True)
        
        # Select features
        available_features = [col for col in FEATURE_COLUMNS + ['car_age', 'km_per_year', 'power_to_engine_ratio'] 
                            if col in df.columns]
        
        X = df[available_features]
        y = df[TARGET_COLUMN]
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=test_size, random_state=RANDOM_STATE
        )
        
        # Scale if requested
        if scale:
            X_train = self.scale_features(X_train, fit=True)
            X_test = self.scale_features(X_test, fit=False)
        
        logger.info(f"Data preparation complete!")
        logger.info(f"Training set: {X_train.shape}")
        logger.info(f"Test set: {X_test.shape}")
        
        return X_train, X_test, y_train, y_test
    
    def save_processed_data(self, X_train, X_test, y_train, y_test):
        """Save processed data to disk"""
        logger.info("Saving processed data...")
        
        X_train.to_csv(PROCESSED_DATA_DIR / "X_train.csv", index=False)
        X_test.to_csv(PROCESSED_DATA_DIR / "X_test.csv", index=False)
        y_train.to_csv(PROCESSED_DATA_DIR / "y_train.csv", index=False)
        y_test.to_csv(PROCESSED_DATA_DIR / "y_test.csv", index=False)
        
        logger.info(f"Processed data saved to {PROCESSED_DATA_DIR}")


if __name__ == "__main__":
    # Example usage
    loader = CarDataLoader()
    X_train, X_test, y_train, y_test = loader.prepare_data()
    loader.save_processed_data(X_train, X_test, y_train, y_test)
