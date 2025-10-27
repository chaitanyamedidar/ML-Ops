"""Unit tests for data loader"""
import pytest
import pandas as pd
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from src.data.data_loader import CarDataLoader


def test_car_data_loader_initialization():
    """Test CarDataLoader can be initialized"""
    # This will fail if no CSV found, which is expected
    with pytest.raises(FileNotFoundError):
        loader = CarDataLoader()


def test_feature_engineering():
    """Test feature engineering creates expected columns"""
    loader = CarDataLoader.__new__(CarDataLoader)  # Create without __init__
    
    # Create sample data
    df = pd.DataFrame({
        'year': [2015, 2016, 2017],
        'km_driven': [50000, 30000, 20000],
        'max_power': [100, 120, 90],
        'engine': [1200, 1500, 1000]
    })
    
    result = loader.feature_engineering(df)
    
    # Check new features are created
    assert 'car_age' in result.columns
    assert 'km_per_year' in result.columns
    assert 'power_to_engine_ratio' in result.columns


def test_data_cleaning():
    """Test data cleaning removes nulls"""
    loader = CarDataLoader.__new__(CarDataLoader)
    
    # Create data with nulls
    df = pd.DataFrame({
        'selling_price': [100000, None, 200000],
        'year': [2015, 2016, 2017],
        'km_driven': [50000, 30000, 20000]
    })
    
    result = loader.clean_data(df)
    
    # Null in target should be removed
    assert len(result) == 2
    assert result['selling_price'].isna().sum() == 0
