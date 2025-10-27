"""Unit tests for models"""
import pytest
import numpy as np
import pandas as pd
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from src.models.model import CarPriceModel


def test_model_initialization():
    """Test model can be initialized"""
    model = CarPriceModel(model_type='linear')
    assert model is not None
    assert model.model_type == 'linear'


def test_invalid_model_type():
    """Test invalid model type raises error"""
    with pytest.raises(ValueError):
        CarPriceModel(model_type='invalid_model')


def test_model_training():
    """Test model can be trained"""
    # Create dummy data
    X = pd.DataFrame(np.random.rand(100, 5), columns=['a', 'b', 'c', 'd', 'e'])
    y = pd.Series(np.random.rand(100) * 100000)
    
    model = CarPriceModel(model_type='linear')
    model.train(X, y)
    
    # Model should be fitted
    assert hasattr(model.model, 'coef_')


def test_model_prediction():
    """Test model can make predictions"""
    X_train = pd.DataFrame(np.random.rand(100, 5), columns=['a', 'b', 'c', 'd', 'e'])
    y_train = pd.Series(np.random.rand(100) * 100000)
    
    model = CarPriceModel(model_type='linear')
    model.train(X_train, y_train)
    
    X_test = pd.DataFrame(np.random.rand(10, 5), columns=['a', 'b', 'c', 'd', 'e'])
    predictions = model.predict(X_test)
    
    assert len(predictions) == 10
    assert all(isinstance(p, (int, float, np.number)) for p in predictions)


def test_model_evaluation():
    """Test model evaluation returns metrics"""
    X = pd.DataFrame(np.random.rand(100, 5), columns=['a', 'b', 'c', 'd', 'e'])
    y = pd.Series(np.random.rand(100) * 100000)
    
    model = CarPriceModel(model_type='linear')
    model.train(X, y)
    
    metrics = model.evaluate(X, y)
    
    # Check all expected metrics are present
    assert 'rmse' in metrics
    assert 'mae' in metrics
    assert 'r2_score' in metrics
    assert 'mape' in metrics
    
    # Check metrics are numbers
    assert all(isinstance(v, (int, float)) for v in metrics.values())
