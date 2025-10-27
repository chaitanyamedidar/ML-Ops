// Simple proxy server to handle CORS for Databricks endpoint
const express = require('express');
const cors = require('cors');
const axios = require('axios');
require('dotenv').config();

const app = express();
const PORT = 5000;

// Enable CORS for frontend
app.use(cors());
app.use(express.json());

// Databricks configuration
const DATABRICKS_URL = process.env.DATABRICKS_URL || 'https://dbc-949a7387-6c7d.cloud.databricks.com/serving-endpoints/car-price-predictor-endpoint/invocations';
const DATABRICKS_TOKEN = process.env.DATABRICKS_TOKEN;

// Health check endpoint
app.get('/health', (req, res) => {
  res.json({ status: 'healthy', service: 'Databricks Proxy' });
});

// Model info endpoint
app.get('/model/info', (req, res) => {
  res.json({ 
    model_name: 'used_car_price_predictor',
    version: '2',
    source: 'Databricks Model Serving'
  });
});

// Prediction endpoint - proxy to Databricks
app.post('/predict', async (req, res) => {
  try {
    console.log('Received prediction request:', req.body);
    
    // Extract form data
    const formData = req.body;
    
    // Encode categorical variables
    const fuelMap = { 'Petrol': 0, 'Diesel': 1, 'CNG': 2, 'LPG': 3, 'Electric': 4 };
    const sellerMap = { 'Individual': 0, 'Dealer': 1, 'Trustmark Dealer': 2 };
    const transmissionMap = { 'Manual': 0, 'Automatic': 1 };
    const ownerMap = { 
      'First Owner': 0, 
      'Second Owner': 1, 
      'Third Owner': 2, 
      'Fourth & Above Owner': 3 
    };
    
    // Calculate engineered features
    const currentYear = new Date().getFullYear();
    const car_age = currentYear - formData.year;
    const km_per_year = formData.km_driven / (car_age + 1);
    const power_to_engine_ratio = formData.max_power / (formData.engine + 1);
    
    // Prepare Databricks payload
    const databricksPayload = {
      dataframe_records: [{
        year: parseFloat(formData.year),
        km_driven: parseFloat(formData.km_driven),
        mileage: parseFloat(formData.mileage),
        engine: parseFloat(formData.engine),
        max_power: parseFloat(formData.max_power),
        seats: parseFloat(formData.seats),
        fuel_encoded: fuelMap[formData.fuel] || 0,
        seller_type_encoded: sellerMap[formData.seller_type] || 0,
        transmission_encoded: transmissionMap[formData.transmission] || 0,
        owner_encoded: ownerMap[formData.owner] || 0,
        car_age: car_age,
        km_per_year: km_per_year,
        power_to_engine_ratio: power_to_engine_ratio
      }]
    };
    
    console.log('Sending to Databricks:', databricksPayload);
    
    // Call Databricks endpoint
    const response = await axios.post(DATABRICKS_URL, databricksPayload, {
      headers: {
        'Authorization': `Bearer ${DATABRICKS_TOKEN}`,
        'Content-Type': 'application/json'
      }
    });
    
    console.log('Databricks response:', response.data);
    
    // Transform response to match frontend expectations
    res.json({
      predicted_price: response.data.predictions[0],
      model_name: 'used_car_price_predictor',
      confidence: 'High',
      prediction_time: 'N/A'
    });
    
  } catch (error) {
    console.error('Prediction error:', error.response?.data || error.message);
    res.status(500).json({
      error: 'Prediction failed',
      details: error.response?.data || error.message
    });
  }
});

app.listen(PORT, () => {
  console.log(`🚀 Proxy server running on http://localhost:${PORT}`);
  console.log(`📡 Proxying to: ${DATABRICKS_URL}`);
  console.log(`🔑 Token configured: ${DATABRICKS_TOKEN ? 'Yes' : 'No'}`);
});
