import React from 'react';

function LandingPage({ onGetStarted }) {
  return (
    <div className="min-h-screen bg-gradient-main overflow-hidden">
      {/* Animated Background Elements */}
      <div className="absolute inset-0 overflow-hidden pointer-events-none">
        <div className="absolute top-20 left-10 w-32 h-32 bg-burnt_sienna/20 rounded-lg animate-float" />
        <div className="absolute top-40 right-20 w-24 h-24 bg-columbia_blue/20 rounded-lg animate-float-delayed" />
        <div className="absolute bottom-20 left-1/4 w-20 h-20 bg-dutch_white/20 rounded-lg animate-float" />
        <div className="absolute bottom-40 right-1/3 w-28 h-28 bg-burnt_sienna/10 rounded-lg animate-float-delayed" />
      </div>

      {/* Main Content */}
      <div className="relative z-10 container mx-auto px-6 py-12">
        {/* Header */}
        <nav className="flex justify-between items-center mb-20">
          <div className="flex items-center gap-3">
            
            <span className="text-2xl font-bold text-dutch_white">CarPredict</span>
          </div>
          <div className="flex gap-4">
            <a href="#features" className="text-dutch_white hover:text-burnt_sienna transition px-4 py-2">
              Features
            </a>
            <a href="#about" className="text-dutch_white hover:text-burnt_sienna transition px-4 py-2">
              About
            </a>
          </div>
        </nav>

        {/* Hero Section */}
        <div className="grid lg:grid-cols-2 gap-12 items-center min-h-[70vh]">
          {/* Left Content */}
          <div className="space-y-8 animate-slide-in-left">
            <div className="inline-block">
              <span className="px-4 py-2 bg-burnt_sienna/20 border border-burnt_sienna text-burnt_sienna-700 rounded-full text-sm font-semibold">
                AI-Powered Price Prediction
              </span>
            </div>
            
            <h1 className="text-6xl md:text-7xl font-bold text-dutch_white leading-tight">
              Know Your
              <br />
              <span className="text-burnt_sienna">Car's Worth</span>
              <br />
              In Seconds
            </h1>
            
            <p className="text-xl text-columbia_blue-700 leading-relaxed max-w-xl">
              Get instant, accurate price predictions powered by advanced machine learning. 
              Built with MLflow, deployed with confidence.
            </p>

            <div className="flex flex-wrap gap-4">
              <button
                onClick={onGetStarted}
                className="px-8 py-4 bg-gradient-btn text-dutch_white font-bold text-lg rounded-xl hover:shadow-2xl hover:-translate-y-1 transition-all flex items-center gap-2"
              >
                Get Started Free
                <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5l7 7-7 7" />
                </svg>
              </button>
              
              <button className="px-8 py-4 bg-white/10 backdrop-blur-sm border-2 border-dutch_white text-dutch_white font-bold text-lg rounded-xl hover:bg-white/20 transition-all">
                View Demo
              </button>
            </div>

            {/* Stats */}
            <div className="grid grid-cols-3 gap-6 pt-8">
              <div className="text-center">
                <div className="text-4xl font-bold text-burnt_sienna">99%</div>
                <div className="text-sm text-columbia_blue-700 mt-1">Accuracy</div>
              </div>
              <div className="text-center">
                <div className="text-4xl font-bold text-burnt_sienna">5K+</div>
                <div className="text-sm text-columbia_blue-700 mt-1">Predictions</div>
              </div>
              <div className="text-center">
                <div className="text-4xl font-bold text-burnt_sienna">&lt;1s</div>
                <div className="text-sm text-columbia_blue-700 mt-1">Response Time</div>
              </div>
            </div>
          </div>

          {/* Right Content - Pixelated Car */}
          <div className="relative animate-slide-in-right">
            <div className="relative mx-auto w-full max-w-lg">
              {/* Glow Effect */}
              <div className="absolute inset-0 bg-burnt_sienna/30 blur-3xl rounded-full animate-pulse" />
              
              {/* Pixelated Car SVG */}
              <div className="relative pixel-car-container">
                <svg viewBox="0 0 200 120" className="w-full h-auto drop-shadow-2xl">
                  {/* Car Body - Pixelated Style */}
                  <rect x="20" y="50" width="160" height="40" fill="#dd6e42" className="pixel-block" />
                  <rect x="40" y="30" width="120" height="20" fill="#c25022" className="pixel-block" />
                  
                  {/* Windows */}
                  <rect x="50" y="35" width="35" height="15" fill="#c0d6df" className="pixel-block animate-pulse-slow" />
                  <rect x="115" y="35" width="35" height="15" fill="#c0d6df" className="pixel-block animate-pulse-slow" />
                  
                  {/* Wheels */}
                  <circle cx="50" cy="90" r="15" fill="#03254e" className="pixel-block animate-spin-slow" />
                  <circle cx="50" cy="90" r="8" fill="#e8dab2" className="pixel-block" />
                  <circle cx="150" cy="90" r="15" fill="#03254e" className="pixel-block animate-spin-slow" />
                  <circle cx="150" cy="90" r="8" fill="#e8dab2" className="pixel-block" />
                  
                  {/* Headlights */}
                  <rect x="175" y="60" width="8" height="8" fill="#fbbf24" className="pixel-block animate-pulse" />
                  <rect x="175" y="72" width="8" height="8" fill="#fbbf24" className="pixel-block animate-pulse" />
                  
                  {/* Details */}
                  <rect x="70" y="60" width="60" height="5" fill="#923c1a" className="pixel-block" />
                  <rect x="30" y="55" width="10" height="10" fill="#c0d6df" className="pixel-block" />
                </svg>
              </div>

              {/* Floating Elements */}
              <div className="absolute -top-4 -right-4 bg-burnt_sienna text-white px-4 py-2 rounded-lg font-bold shadow-xl animate-bounce-slow">
                ₹ Smart Pricing
              </div>
              <div className="absolute -bottom-4 -left-4 bg-oxford_blue text-dutch_white px-4 py-2 rounded-lg font-bold shadow-xl animate-bounce-delayed">
                ML Powered
              </div>
            </div>
          </div>
        </div>

        {/* Features Section */}
        <div id="features" className="mt-32 mb-20">
          <div className="text-center mb-16">
            <h2 className="text-5xl font-bold text-dutch_white mb-4">
              Why Choose CarPredict?
            </h2>
            <p className="text-xl text-columbia_blue-700">
              Built with cutting-edge MLOps practices
            </p>
          </div>

          <div className="grid md:grid-cols-3 gap-8">
            {/* Feature 1 */}
            <div className="bg-white/10 backdrop-blur-lg rounded-2xl p-8 hover:bg-white/20 transition-all hover:-translate-y-2 border border-white/20">
             
              <h3 className="text-2xl font-bold text-dutch_white mb-4">Accurate Predictions</h3>
              <p className="text-columbia_blue-700">
                4 ML models trained on 5000+ real car data points. Get the most accurate price estimates instantly.
              </p>
            </div>

            {/* Feature 2 */}
            <div className="bg-white/10 backdrop-blur-lg rounded-2xl p-8 hover:bg-white/20 transition-all hover:-translate-y-2 border border-white/20">
            
              <h3 className="text-2xl font-bold text-dutch_white mb-4">Lightning Fast</h3>
              <p className="text-columbia_blue-700">
                Get predictions in under 1 second. Real-time API with optimized model serving.
              </p>
            </div>

            {/* Feature 3 */}
            <div className="bg-white/10 backdrop-blur-lg rounded-2xl p-8 hover:bg-white/20 transition-all hover:-translate-y-2 border border-white/20">
             
              <h3 className="text-2xl font-bold text-dutch_white mb-4">MLflow Tracking</h3>
              <p className="text-columbia_blue-700">
                Complete experiment tracking, model versioning, and deployment monitoring with MLflow.
              </p>
            </div>
          </div>
        </div>

        {/* Tech Stack */}
        <div className="mt-20 bg-white/10 backdrop-blur-lg rounded-2xl p-12 border border-white/20">
          <h3 className="text-3xl font-bold text-dutch_white text-center mb-8">
            Built With Modern Tech Stack
          </h3>
          <div className="flex flex-wrap justify-center gap-6">
            {['React', 'Tailwind CSS', 'Flask', 'MLflow', 'Scikit-learn', 'XGBoost', 'Docker', 'Kubernetes'].map((tech) => (
              <div key={tech} className="px-6 py-3 bg-oxford_blue/50 rounded-lg text-dutch_white font-semibold hover:bg-burnt_sienna transition-all cursor-pointer">
                {tech}
              </div>
            ))}
          </div>
        </div>

        {/* CTA Section */}
        <div className="mt-32 text-center">
          <h2 className="text-5xl font-bold text-dutch_white mb-6">
            Ready to Predict Your Car's Price?
          </h2>
          <p className="text-xl text-columbia_blue-700 mb-8 max-w-2xl mx-auto">
            Join thousands of users who trust our AI-powered predictions. Get started in seconds, no sign-up required.
          </p>
          <button
            onClick={onGetStarted}
            className="px-12 py-5 bg-gradient-btn text-dutch_white font-bold text-xl rounded-xl hover:shadow-2xl hover:-translate-y-2 transition-all inline-flex items-center gap-3"
          >
            Start Predicting Now
            <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 7l5 5m0 0l-5 5m5-5H6" />
            </svg>
          </button>
        </div>

        {/* Footer */}
        <footer id="about" className="mt-32 pt-12 border-t border-white/20 text-center">
          <div className="grid md:grid-cols-3 gap-8 mb-8">
            <div>
              <h4 className="text-dutch_white font-bold mb-3">CarPredict</h4>
              <p className="text-columbia_blue-700 text-sm">
                AI-powered car price prediction platform built with modern MLOps practices.
              </p>
            </div>
            <div>
              <h4 className="text-dutch_white font-bold mb-3">Technology</h4>
              <p className="text-columbia_blue-700 text-sm">
                MLflow • React • Flask<br />Docker • Kubernetes • CI/CD
              </p>
            </div>
            <div>
              <h4 className="text-dutch_white font-bold mb-3">Project</h4>
              <p className="text-columbia_blue-700 text-sm">
                MLOps Assessment 2025<br />Complete End-to-End Pipeline
              </p>
            </div>
          </div>
          <p className="text-columbia_blue-700">
            © 2025 hehehehahahaha
          </p>
        </footer>
      </div>
    </div>
  );
}

export default LandingPage;
