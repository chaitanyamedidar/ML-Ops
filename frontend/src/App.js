import React, { useState } from 'react';
import LandingPage from './components/LandingPage';
import PredictorForm from './components/PredictorForm';

function App() {
  const [showPredictor, setShowPredictor] = useState(false);

  return (
    <div className="min-h-screen bg-oxford_blue-900">
      {showPredictor ? (
        <PredictorForm onBack={() => setShowPredictor(false)} />
      ) : (
        <LandingPage onGetStarted={() => setShowPredictor(true)} />
      )}
    </div>
  );
}

export default App;

