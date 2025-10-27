import React, { useState, useEffect } from 'react';
import axios from 'axios';

function PredictorForm({ onBack }) {
  const [formData, setFormData] = useState({
    year: 2020,
    km_driven: 50000,
    fuel: 'Petrol',
    seller_type: 'Individual',
    transmission: 'Manual',
    owner: 'First Owner',
    mileage: 20,
    engine: 1500,
    max_power: 100,
    seats: 5
  });

  const [prediction, setPrediction] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [modelInfo, setModelInfo] = useState(null);
  const [apiHealth, setApiHealth] = useState(true); // Assume Databricks endpoint is healthy

  const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000';
  const DATABRICKS_TOKEN = process.env.REACT_APP_DATABRICKS_TOKEN;
  const IS_DATABRICKS = API_URL.includes('databricks.com');

  // Skip health check for Databricks endpoint
  useEffect(() => {
    if (!IS_DATABRICKS) {
      checkHealth();
      getModelInfo();
    } else {
      setApiHealth(true);
      setModelInfo({ model_name: 'Databricks Serving', version: '2' });
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  const checkHealth = async () => {
    try {
      const response = await axios.get(`${API_URL}/health`);
      setApiHealth(response.data.status === 'healthy');
    } catch (err) {
      setApiHealth(false);
      console.error('API health check failed:', err);
    }
  };

  const getModelInfo = async () => {
    try {
      const response = await axios.get(`${API_URL}/model/info`);
      setModelInfo(response.data);
    } catch (err) {
      console.error('Failed to fetch model info:', err);
    }
  };

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: name === 'year' || name === 'km_driven' || name === 'mileage' || 
              name === 'engine' || name === 'max_power' || name === 'seats'
        ? parseFloat(value) 
        : value
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError(null);
    setPrediction(null);

    // Start timing
    const startTime = performance.now();

    try {
      let response;
      
      if (IS_DATABRICKS) {
        // Databricks endpoint format
        // Encode categorical variables
        const fuelMap = { 'Petrol': 0, 'Diesel': 1, 'CNG': 2, 'LPG': 3, 'Electric': 4 };
        const sellerMap = { 'Individual': 0, 'Dealer': 1, 'Trustmark Dealer': 2 };
        const transmissionMap = { 'Manual': 0, 'Automatic': 1 };
        const ownerMap = { 'First Owner': 0, 'Second Owner': 1, 'Third Owner': 2, 'Fourth & Above Owner': 3 };
        
        const currentYear = new Date().getFullYear();
        const car_age = currentYear - formData.year;
        const km_per_year = formData.km_driven / (car_age + 1);
        const power_to_engine_ratio = formData.max_power / (formData.engine + 1);
        
        const databricksPayload = {
          dataframe_records: [{
            year: formData.year,
            km_driven: formData.km_driven,
            mileage: formData.mileage,
            engine: formData.engine,
            max_power: formData.max_power,
            seats: formData.seats,
            fuel_encoded: fuelMap[formData.fuel] || 0,
            seller_type_encoded: sellerMap[formData.seller_type] || 0,
            transmission_encoded: transmissionMap[formData.transmission] || 0,
            owner_encoded: ownerMap[formData.owner] || 0,
            car_age: car_age,
            km_per_year: km_per_year,
            power_to_engine_ratio: power_to_engine_ratio
          }]
        };
        
        response = await axios.post(API_URL, databricksPayload, {
          headers: {
            'Authorization': `Bearer ${DATABRICKS_TOKEN}`,
            'Content-Type': 'application/json'
          }
        });
        
        // Calculate prediction time
        const endTime = performance.now();
        const predictionTime = Math.round(endTime - startTime);
        
        // Transform Databricks response to match expected format
        setPrediction({
          predicted_price: response.data.predictions[0],
          model_name: 'Databricks Model Serving',
          confidence: 'High',
          prediction_time: predictionTime
        });
      } else {
        // Flask API format
        response = await axios.post(`${API_URL}/predict`, formData);
        
        // Calculate prediction time if not provided
        if (!response.data.prediction_time) {
          const endTime = performance.now();
          response.data.prediction_time = Math.round(endTime - startTime);
        }
        
        setPrediction(response.data);
      }
    } catch (err) {
      // Better error logging
      console.error('Full error:', err);
      console.error('Error response:', err.response);
      console.error('Error message:', err.message);
      
      let errorMessage = 'Failed to get prediction. ';
      
      if (err.response) {
        // Server responded with error
        errorMessage += `Status ${err.response.status}: ${err.response.data?.error_code || err.response.data?.message || JSON.stringify(err.response.data)}`;
      } else if (err.request) {
        // Request made but no response
        errorMessage += 'No response from server. Check CORS or network connection.';
      } else {
        // Something else happened
        errorMessage += err.message;
      }
      
      setError(errorMessage);
      console.error('Prediction error:', err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen p-5 bg-gradient-main">
      <div className="max-w-7xl mx-auto">
        {/* Header */}
        <header className="text-center text-dutch_white mb-10">
          <div className="flex justify-between items-center mb-6">
            <button
              onClick={onBack}
              className="px-4 py-2 bg-white/10 backdrop-blur-sm border border-dutch_white text-dutch_white rounded-lg hover:bg-white/20 transition-all flex items-center gap-2"
            >
              <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 19l-7-7 7-7" />
              </svg>
              Back to Home
            </button>
            <div className="flex items-center gap-3">
              <span className="text-2xl font-bold">CarPredict</span>
            </div>
            <div className="w-24" /> {/* Spacer for centering */}
          </div>

          <h1 className="text-4xl md:text-5xl font-bold mb-3 drop-shadow-lg">
            Car Price Predictor
          </h1>
          <p className="text-xl text-columbia_blue-600 mb-6">
            Enter your car details below
          </p>
          
          <div className="flex justify-center gap-4 flex-wrap">
            <span className={`px-5 py-2 rounded-full text-sm font-medium border ${
              apiHealth 
                ? 'bg-burnt_sienna/20 border-burnt_sienna text-dutch_white' 
                : 'bg-columbia_blue/20 border-columbia_blue text-dutch_white'
            }`}>
              {apiHealth ? 'API Online' : 'API Offline'}
            </span>
            {modelInfo && (
              <span className="bg-dutch_white/20 border border-dutch_white px-5 py-2 rounded-full text-sm font-medium text-dutch_white">
                Model: {modelInfo.model_name || 'Unknown'} v{modelInfo.version || '1'}
              </span>
            )}
          </div>
        </header>

        {/* Main Content */}
        <div className="grid gap-8">
          {/* Form */}
          <form onSubmit={handleSubmit} className="bg-white p-8 rounded-2xl shadow-2xl">
            <h2 className="text-3xl font-bold text-oxford_blue mb-6">
              Vehicle Information
            </h2>
            
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 mb-6">
              {/* Year */}
              <div className="flex flex-col">
                <label className="font-semibold mb-2 text-oxford_blue-100">Year</label>
                <input
                  type="number"
                  name="year"
                  value={formData.year}
                  onChange={handleChange}
                  min="2000"
                  max="2025"
                  required
                  className="px-4 py-3 border-2 border-columbia_blue rounded-lg focus:outline-none focus:border-burnt_sienna focus:ring-2 focus:ring-burnt_sienna/20 transition"
                />
              </div>

              {/* Kilometers Driven */}
              <div className="flex flex-col">
                <label className="font-semibold mb-2 text-oxford_blue-100">Kilometers Driven</label>
                <input
                  type="number"
                  name="km_driven"
                  value={formData.km_driven}
                  onChange={handleChange}
                  min="0"
                  required
                  className="px-4 py-3 border-2 border-columbia_blue rounded-lg focus:outline-none focus:border-burnt_sienna focus:ring-2 focus:ring-burnt_sienna/20 transition"
                />
              </div>

              {/* Fuel Type */}
              <div className="flex flex-col">
                <label className="font-semibold mb-2 text-oxford_blue-100">Fuel Type</label>
                <select 
                  name="fuel" 
                  value={formData.fuel} 
                  onChange={handleChange} 
                  required
                  className="px-4 py-3 border-2 border-columbia_blue rounded-lg focus:outline-none focus:border-burnt_sienna focus:ring-2 focus:ring-burnt_sienna/20 transition"
                >
                  <option value="Petrol">Petrol</option>
                  <option value="Diesel">Diesel</option>
                  <option value="CNG">CNG</option>
                  <option value="LPG">LPG</option>
                  <option value="Electric">Electric</option>
                </select>
              </div>

              {/* Seller Type */}
              <div className="flex flex-col">
                <label className="font-semibold mb-2 text-oxford_blue-100">Seller Type</label>
                <select 
                  name="seller_type" 
                  value={formData.seller_type} 
                  onChange={handleChange} 
                  required
                  className="px-4 py-3 border-2 border-columbia_blue rounded-lg focus:outline-none focus:border-burnt_sienna focus:ring-2 focus:ring-burnt_sienna/20 transition"
                >
                  <option value="Individual">Individual</option>
                  <option value="Dealer">Dealer</option>
                  <option value="Trustmark Dealer">Trustmark Dealer</option>
                </select>
              </div>

              {/* Transmission */}
              <div className="flex flex-col">
                <label className="font-semibold mb-2 text-oxford_blue-100">Transmission</label>
                <select 
                  name="transmission" 
                  value={formData.transmission} 
                  onChange={handleChange} 
                  required
                  className="px-4 py-3 border-2 border-columbia_blue rounded-lg focus:outline-none focus:border-burnt_sienna focus:ring-2 focus:ring-burnt_sienna/20 transition"
                >
                  <option value="Manual">Manual</option>
                  <option value="Automatic">Automatic</option>
                </select>
              </div>

              {/* Owner */}
              <div className="flex flex-col">
                <label className="font-semibold mb-2 text-oxford_blue-100">Owner</label>
                <select 
                  name="owner" 
                  value={formData.owner} 
                  onChange={handleChange} 
                  required
                  className="px-4 py-3 border-2 border-columbia_blue rounded-lg focus:outline-none focus:border-burnt_sienna focus:ring-2 focus:ring-burnt_sienna/20 transition"
                >
                  <option value="First Owner">First Owner</option>
                  <option value="Second Owner">Second Owner</option>
                  <option value="Third Owner">Third Owner</option>
                  <option value="Fourth & Above Owner">Fourth & Above Owner</option>
                </select>
              </div>

              {/* Mileage */}
              <div className="flex flex-col">
                <label className="font-semibold mb-2 text-oxford_blue-100">Mileage (kmpl)</label>
                <input
                  type="number"
                  name="mileage"
                  value={formData.mileage}
                  onChange={handleChange}
                  step="0.1"
                  min="0"
                  required
                  className="px-4 py-3 border-2 border-columbia_blue rounded-lg focus:outline-none focus:border-burnt_sienna focus:ring-2 focus:ring-burnt_sienna/20 transition"
                />
              </div>

              {/* Engine */}
              <div className="flex flex-col">
                <label className="font-semibold mb-2 text-oxford_blue-100">Engine (CC)</label>
                <input
                  type="number"
                  name="engine"
                  value={formData.engine}
                  onChange={handleChange}
                  min="0"
                  required
                  className="px-4 py-3 border-2 border-columbia_blue rounded-lg focus:outline-none focus:border-burnt_sienna focus:ring-2 focus:ring-burnt_sienna/20 transition"
                />
              </div>

              {/* Max Power */}
              <div className="flex flex-col">
                <label className="font-semibold mb-2 text-oxford_blue-100">Max Power (bhp)</label>
                <input
                  type="number"
                  name="max_power"
                  value={formData.max_power}
                  onChange={handleChange}
                  step="0.1"
                  min="0"
                  required
                  className="px-4 py-3 border-2 border-columbia_blue rounded-lg focus:outline-none focus:border-burnt_sienna focus:ring-2 focus:ring-burnt_sienna/20 transition"
                />
              </div>

              {/* Seats */}
              <div className="flex flex-col">
                <label className="font-semibold mb-2 text-oxford_blue-100">Seats</label>
                <input
                  type="number"
                  name="seats"
                  value={formData.seats}
                  onChange={handleChange}
                  min="2"
                  max="8"
                  required
                  className="px-4 py-3 border-2 border-columbia_blue rounded-lg focus:outline-none focus:border-burnt_sienna focus:ring-2 focus:ring-burnt_sienna/20 transition"
                />
              </div>
            </div>

            <button 
              type="submit" 
              disabled={loading || !apiHealth}
              className="w-full py-4 bg-gradient-btn text-dutch_white font-bold text-lg rounded-xl hover:shadow-xl hover:-translate-y-1 transition-all disabled:opacity-50 disabled:cursor-not-allowed"
            >
              {loading ? 'Predicting...' : 'Get Price Prediction'}
            </button>
          </form>

          {/* Error Message */}
          {error && (
            <div className="bg-white p-8 rounded-2xl shadow-2xl border-l-8 border-columbia_blue animate-slide-in">
              <h3 className="text-2xl font-bold text-oxford_blue mb-4">❌ Error</h3>
              <p className="text-oxford_blue-300">{error}</p>
            </div>
          )}

          {/* Prediction Result */}
          {prediction && (
            <div className="bg-white p-8 rounded-2xl shadow-2xl border-l-8 border-burnt_sienna animate-slide-in">
              <h3 className="text-2xl font-bold text-burnt_sienna mb-6">Prediction Result</h3>
              
              <div className="text-6xl md:text-7xl font-bold text-center my-8 bg-gradient-price bg-clip-text text-transparent">
                ₹{prediction.predicted_price?.toLocaleString('en-IN')}
              </div>
              
              <div className="mt-6 pt-6 border-t-2 border-columbia_blue space-y-3">
                <p className="text-oxford_blue-300">
                  <strong className="text-oxford_blue-100">Model Used:</strong> {prediction.model_name || 'ML Model'}
                </p>
                <p className="text-oxford_blue-300">
                  <strong className="text-oxford_blue-100">Confidence:</strong> High
                </p>
                <p className="text-oxford_blue-300">
                  <strong className="text-oxford_blue-100">Prediction Time:</strong> {prediction.prediction_time || 'N/A'}ms
                </p>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

export default PredictorForm;
