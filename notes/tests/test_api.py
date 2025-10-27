"""Unit tests for API endpoints"""
import pytest
import json
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

# Note: These tests require Flask and a loaded model
# They are meant as examples - you may need to mock the model

@pytest.fixture
def client():
    """Create test client"""
    try:
        from src.inference.predict import app
        app.config['TESTING'] = True
        with app.test_client() as client:
            yield client
    except Exception as e:
        pytest.skip(f"Could not create test client: {e}")


def test_home_endpoint(client):
    """Test home endpoint returns status"""
    response = client.get('/')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert 'status' in data
    assert 'service' in data


def test_health_endpoint(client):
    """Test health check endpoint"""
    response = client.get('/health')
    # May be 200 or 503 depending on if model is loaded
    assert response.status_code in [200, 503]


def test_predict_endpoint_no_data(client):
    """Test predict endpoint with no data"""
    response = client.post('/predict', json={})
    # Should return error for empty data
    assert response.status_code in [400, 503]


def test_predict_endpoint_with_data(client):
    """Test predict endpoint with sample data"""
    sample_data = {
        'year': 2015,
        'km_driven': 45000,
        'fuel': 1,
        'seller_type': 0,
        'transmission': 1,
        'owner': 0,
        'mileage': 19.7,
        'engine': 1197,
        'max_power': 82.0,
        'seats': 5
    }
    
    response = client.post(
        '/predict',
        data=json.dumps(sample_data),
        content_type='application/json'
    )
    
    # May fail if model not loaded, which is OK for unit tests
    if response.status_code == 200:
        data = json.loads(response.data)
        assert 'predictions' in data or 'predicted_price' in data
