"""
Model training and evaluation
"""
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import xgboost as xgb
import lightgbm as lgb
import logging

from src.utils.config import MODEL_PARAMS, RANDOM_STATE

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class CarPriceModel:
    """Car price prediction model"""
    
    def __init__(self, model_type='random_forest'):
        """
        Initialize model
        
        Args:
            model_type: One of 'linear', 'random_forest', 'xgboost', 'lightgbm'
        """
        self.model_type = model_type
        self.model = self._create_model()
        
    def _create_model(self):
        """Create model based on type"""
        if self.model_type == 'linear':
            return LinearRegression()
        
        elif self.model_type == 'random_forest':
            params = MODEL_PARAMS.get('random_forest', {})
            return RandomForestRegressor(**params)
        
        elif self.model_type == 'xgboost':
            params = MODEL_PARAMS.get('xgboost', {})
            return xgb.XGBRegressor(**params)
        
        elif self.model_type == 'lightgbm':
            params = MODEL_PARAMS.get('lightgbm', {})
            return lgb.LGBMRegressor(**params)
        
        else:
            raise ValueError(f"Unknown model type: {self.model_type}")
    
    def train(self, X_train, y_train):
        """Train the model"""
        logger.info(f"Training {self.model_type} model...")
        self.model.fit(X_train, y_train)
        logger.info("Training complete!")
        return self
    
    def predict(self, X):
        """Make predictions"""
        return self.model.predict(X)
    
    def evaluate(self, X, y):
        """
        Evaluate model performance
        
        Returns:
            dict: Dictionary of metrics
        """
        predictions = self.predict(X)
        
        metrics = {
            'rmse': np.sqrt(mean_squared_error(y, predictions)),
            'mae': mean_absolute_error(y, predictions),
            'r2_score': r2_score(y, predictions),
            'mape': np.mean(np.abs((y - predictions) / y)) * 100  # Mean Absolute Percentage Error
        }
        
        logger.info(f"Model Evaluation Metrics:")
        for metric, value in metrics.items():
            logger.info(f"  {metric}: {value:.4f}")
        
        return metrics
    
    def get_feature_importance(self, feature_names):
        """Get feature importance (if available)"""
        if hasattr(self.model, 'feature_importances_'):
            importance = pd.DataFrame({
                'feature': feature_names,
                'importance': self.model.feature_importances_
            }).sort_values('importance', ascending=False)
            return importance
        else:
            logger.warning(f"{self.model_type} does not support feature importance")
            return None


def train_multiple_models(X_train, X_test, y_train, y_test):
    """
    Train multiple models and compare performance
    
    Returns:
        dict: Dictionary of trained models and their metrics
    """
    model_types = ['linear', 'random_forest', 'xgboost', 'lightgbm']
    results = {}
    
    for model_type in model_types:
        logger.info(f"\n{'='*50}")
        logger.info(f"Training {model_type} model")
        logger.info(f"{'='*50}")
        
        try:
            model = CarPriceModel(model_type=model_type)
            model.train(X_train, y_train)
            
            # Evaluate
            train_metrics = model.evaluate(X_train, y_train)
            test_metrics = model.evaluate(X_test, y_test)
            
            results[model_type] = {
                'model': model,
                'train_metrics': train_metrics,
                'test_metrics': test_metrics
            }
            
        except Exception as e:
            logger.error(f"Error training {model_type}: {e}")
            continue
    
    return results


if __name__ == "__main__":
    # Example usage
    from src.data.data_loader import CarDataLoader
    
    loader = CarDataLoader()
    X_train, X_test, y_train, y_test = loader.prepare_data()
    
    results = train_multiple_models(X_train, X_test, y_train, y_test)
    
    # Print comparison
    print("\n" + "="*80)
    print("MODEL COMPARISON")
    print("="*80)
    for model_type, result in results.items():
        print(f"\n{model_type.upper()}:")
        print(f"  Test RMSE: {result['test_metrics']['rmse']:.2f}")
        print(f"  Test MAE: {result['test_metrics']['mae']:.2f}")
        print(f"  Test R²: {result['test_metrics']['r2_score']:.4f}")
