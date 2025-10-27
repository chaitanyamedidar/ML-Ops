# Car Price Predictor - Frontend

Beautiful React frontend for the Car Price Prediction MLOps project.

## Features

- 🎨 Modern, responsive UI
- 🚀 Real-time predictions
- 📊 Model information display
- ✅ API health monitoring
- 💫 Smooth animations
- 📱 Mobile-friendly

## Quick Start

### 1. Install Dependencies

```bash
cd frontend
npm install
```

### 2. Configure API URL

Create `.env` file:

```bash
REACT_APP_API_URL=http://localhost:5000
```

### 3. Start Development Server

```bash
npm start
```

The app will open at `http://localhost:3000`

## Make Sure Backend is Running

Before using the frontend, start the Flask API:

```bash
cd ..
python src/inference/predict.py
```

## Build for Production

```bash
npm run build
```

The optimized build will be in the `build/` folder.

## Environment Variables

- `REACT_APP_API_URL` - Backend API URL (default: http://localhost:5000)

## Tech Stack

- React 18
- Axios for API calls
- CSS3 with animations
- Responsive design

## Features

### Input Fields
- Year (2000-2025)
- Kilometers Driven
- Fuel Type (Petrol, Diesel, CNG, LPG, Electric)
- Seller Type (Individual, Dealer, Trustmark Dealer)
- Transmission (Manual, Automatic)
- Owner (First, Second, Third, Fourth & Above)
- Mileage (kmpl)
- Engine (CC)
- Max Power (bhp)
- Seats (2-8)

### Output
- Predicted Price (in ₹)
- Model Name
- Prediction Time
- Confidence Level

## Deployment

### Docker

```bash
docker build -t car-price-frontend .
docker run -p 3000:3000 car-price-frontend
```

### With Backend

Use docker-compose from the root directory:

```bash
cd ..
docker-compose up
```

Access frontend at: http://localhost:3000
Access backend at: http://localhost:5000

## Screenshots

The UI includes:
- Gradient purple background
- White card-based form
- Real-time API status indicator
- Model version display
- Animated prediction results
- Error handling with user-friendly messages
