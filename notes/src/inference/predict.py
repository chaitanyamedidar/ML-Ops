"""
Flask API for serving car price predictions
"""
from flask import Flask, request, jsonify
import mlflow
import mlflow.sklearn
import numpy as np
import pandas as pd
from pathlib import Path
import sys
import logging

sys.path.append(str(Path(__file__).parent.parent))

from src.utils.config import (
    MLFLOW_TRACKING_URI, MLFLOW_MODEL_NAME,
    MODEL_PORT, API_HOST
)

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize Flask app
app = Flask(__name__)

# Global model variable
model = None
model_version = None


def load_model():
    """Load the production model from MLflow"""
    global model, model_version
    
    try:
        mlflow.set_tracking_uri(MLFLOW_TRACKING_URI)
        
        # Load production model
        model_uri = f"models:/{MLFLOW_MODEL_NAME}/Production"
        logger.info(f"Loading model from: {model_uri}")
        
        model = mlflow.sklearn.load_model(model_uri)
        
        # Get model version info
        from mlflow.tracking import MlflowClient
        client = MlflowClient()
        model_metadata = client.get_latest_versions(MLFLOW_MODEL_NAME, stages=["Production"])
        
        if model_metadata:
            model_version = model_metadata[0].version
            logger.info(f"Loaded model version: {model_version}")
        
        logger.info("✅ Model loaded successfully!")
        return True
        
    except Exception as e:
        logger.error(f"❌ Error loading model: {e}")
        return False


@app.route('/')
def home():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'Car Price Prediction API',
        'model_name': MLFLOW_MODEL_NAME,
        'model_version': model_version,
        'model_loaded': model is not None
    })


@app.route('/health')
def health():
    """Kubernetes health check"""
    if model is None:
        return jsonify({'status': 'unhealthy', 'reason': 'model not loaded'}), 503
    return jsonify({'status': 'healthy'})


@app.route('/predict', methods=['POST'])
def predict():
    """
    Predict car price
    
    Expected JSON format:
    {
        "year": 2015,
        "km_driven": 45000,
        "fuel": 1,  # Encoded: 0=Diesel, 1=Petrol, 2=CNG, etc.
        "seller_type": 0,  # Encoded: 0=Individual, 1=Dealer, etc.
        "transmission": 1,  # Encoded: 0=Manual, 1=Automatic
        "owner": 0,  # Encoded: 0=First, 1=Second, etc.
        "mileage": 19.7,
        "engine": 1197,
        "max_power": 82.0,
        "seats": 5
    }
    """
    if model is None:
        return jsonify({
            'error': 'Model not loaded'
        }), 503
    
    try:
        # Get data from request
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        # Convert to DataFrame
        if isinstance(data, list):
            # Batch prediction
            df = pd.DataFrame(data)
        else:
            # Single prediction
            df = pd.DataFrame([data])
        
        logger.info(f"Received prediction request for {len(df)} sample(s)")
        
        # Make prediction
        predictions = model.predict(df)
        
        # Prepare response
        response = {
            'predictions': predictions.tolist(),
            'model_version': model_version,
            'model_name': MLFLOW_MODEL_NAME,
            'count': len(predictions)
        }
        
        # Add confidence intervals (simple approach)
        if len(predictions) == 1:
            pred = predictions[0]
            response['predicted_price'] = round(float(pred), 2)
            response['confidence_interval'] = {
                'lower': round(float(pred * 0.9), 2),  # -10%
                'upper': round(float(pred * 1.1), 2)   # +10%
            }
        
        logger.info(f"Prediction complete: {predictions}")
        
        return jsonify(response)
    
    except Exception as e:
        logger.error(f"Prediction error: {e}")
        return jsonify({
            'error': str(e),
            'message': 'Failed to make prediction'
        }), 500


@app.route('/predict/batch', methods=['POST'])
def predict_batch():
    """Batch prediction endpoint"""
    return predict()  # Same logic as single prediction


@app.route('/model/info', methods=['GET'])
def model_info():
    """Get model information"""
    if model is None:
        return jsonify({'error': 'Model not loaded'}), 503
    
    try:
        from mlflow.tracking import MlflowClient
        client = MlflowClient()
        
        # Get model metadata
        model_metadata = client.get_latest_versions(MLFLOW_MODEL_NAME, stages=["Production"])
        
        if model_metadata:
            version_info = model_metadata[0]
            run = client.get_run(version_info.run_id)
            
            return jsonify({
                'model_name': MLFLOW_MODEL_NAME,
                'version': version_info.version,
                'stage': version_info.current_stage,
                'run_id': version_info.run_id,
                'metrics': run.data.metrics,
                'parameters': run.data.params
            })
        else:
            return jsonify({'error': 'No production model found'}), 404
    
    except Exception as e:
        logger.error(f"Error getting model info: {e}")
        return jsonify({'error': str(e)}), 500


@app.route('/model/reload', methods=['POST'])
def reload_model():
    """Reload the model (useful for updating to new version)"""
    logger.info("Reloading model...")
    success = load_model()
    
    if success:
        return jsonify({
            'status': 'success',
            'message': 'Model reloaded successfully',
            'version': model_version
        })
    else:
        return jsonify({
            'status': 'error',
            'message': 'Failed to reload model'
        }), 500


if __name__ == '__main__':
    # Load model on startup
    logger.info("Starting Car Price Prediction API...")
    load_model()
    
    # Run Flask app
    app.run(
        host=API_HOST,
        port=MODEL_PORT,
        debug=False
    )
