# 🚀 Quick Start Guide - Used Car Price Prediction MLOps

## ⏱️ 2-Hour Implementation Plan

### **Phase 1: Data & Training (45 minutes)**

#### Step 1: Download Dataset (5 min)
1. Go to [Kaggle - Vehicle Dataset](https://www.kaggle.com/datasets/nehalbirla/vehicle-dataset-from-cardekho)
2. Download `CAR DETAILS FROM CAR DEKHO.csv`
3. Place in `data/raw/` folder

#### Step 2: Setup Databricks (10 min)
1. Create Databricks Community Edition account (free): https://community.cloud.databricks.com
2. Get your workspace URL and token:
   - Click on user icon → Settings → Access Tokens
   - Generate new token
3. Update `.env` file with your credentials

#### Step 3: Upload Data to Databricks (5 min)
1. In Databricks, go to: Data → Add Data → Upload File
2. Upload the CSV file
3. Note the path: `/FileStore/tables/car_data.csv`

#### Step 4: Run Training Notebook (25 min)
1. In Databricks, import notebook: `notebooks/databricks_mlflow_training.py`
2. **IMPORTANT**: Skip the package installation cell (libraries are pre-installed)
3. Run all cells starting from "Import libraries"
4. This will:
   - ✅ Train 4 models (Linear, RF, XGBoost, LightGBM)
   - ✅ Log everything to MLflow
   - ✅ Register best model
   - ✅ Transition to Staging

**💡 Tip**: If you get import errors, use Databricks Runtime ML (has all libraries pre-installed)

### **Phase 2: Docker & API (35 minutes)**

#### Step 5: Test API Locally (15 min)
```powershell
# Install dependencies
pip install -r requirements.txt

# Set environment variables
cp .env.example .env
# Edit .env with your Databricks credentials

# Run API
python src/inference/predict.py
```

Test endpoint:
```powershell
curl -X POST http://localhost:5000/predict -H "Content-Type: application/json" -d "{\"year\": 2015, \"km_driven\": 45000, \"fuel\": 1, \"seller_type\": 0, \"transmission\": 1, \"owner\": 0, \"mileage\": 19.7, \"engine\": 1197, \"max_power\": 82.0, \"seats\": 5, \"car_age\": 9, \"km_per_year\": 5000, \"power_to_engine_ratio\": 0.068}"
```

#### Step 6: Build Docker Image (10 min)
```powershell
# Build
docker build -t car-price-predictor:latest -f docker/Dockerfile .

# Run
docker run -p 5000:5000 --env-file .env car-price-predictor:latest
```

#### Step 7: Test Docker Container (10 min)
```powershell
# Test health
curl http://localhost:5000/health

# Test prediction
curl -X POST http://localhost:5000/predict -H "Content-Type: application/json" -d "{\"year\": 2015, \"km_driven\": 45000, \"fuel\": 1, \"seller_type\": 0, \"transmission\": 1, \"owner\": 0, \"mileage\": 19.7, \"engine\": 1197, \"max_power\": 82.0, \"seats\": 5, \"car_age\": 9, \"km_per_year\": 5000, \"power_to_engine_ratio\": 0.068}"
```

### **Phase 3: CI/CD & Documentation (40 minutes)**

#### Step 8: GitHub Setup (15 min)
```powershell
# Initialize git
git init
git add .
git commit -m "Initial commit: MLOps car price prediction"

# Create GitHub repo and push
git remote add origin https://github.com/yourusername/car-price-mlops.git
git branch -M main
git push -u origin main
```

#### Step 9: Configure GitHub Secrets (10 min)
In GitHub repo → Settings → Secrets → Actions:
- `DATABRICKS_HOST`: Your Databricks workspace URL
- `DATABRICKS_TOKEN`: Your Databricks token
- `KUBE_CONFIG`: (Optional) Your Kubernetes config

#### Step 10: Enable GitHub Actions (5 min)
- Go to Actions tab
- Enable workflows
- Workflows will run on next push

#### Step 11: Final Documentation (10 min)
1. Update README.md with:
   - Your team members
   - Your Kaggle dataset link
   - Your deployment URLs
2. Take screenshots of:
   - MLflow UI showing experiments
   - Model registry with versions
   - API working
3. Create presentation slides

---

## 📋 Verification Checklist

- [ ] Dataset downloaded and uploaded to Databricks
- [ ] Databricks notebook runs successfully
- [ ] MLflow shows 4 experiment runs
- [ ] Best model registered in Model Registry
- [ ] Model in "Staging" stage
- [ ] Flask API runs locally
- [ ] Docker image builds successfully
- [ ] Docker container serves predictions
- [ ] GitHub repo created and code pushed
- [ ] GitHub Actions workflows configured
- [ ] Documentation updated with your info

---

## 🎯 What You'll Have After 2 Hours

1. ✅ **Trained ML Models**: 4 models tracked in MLflow
2. ✅ **Model Registry**: Versioned model in Databricks
3. ✅ **API Service**: Flask API serving predictions
4. ✅ **Docker Container**: Containerized application
5. ✅ **Kubernetes Configs**: Ready for cloud deployment
6. ✅ **CI/CD Pipeline**: Automated testing and deployment
7. ✅ **Documentation**: Complete README and guides

---

## 💡 Tips for Success

1. **Focus on Core Features First**: Get training and API working before K8s
2. **Use Databricks Community**: It's free and has everything you need
3. **Test Each Step**: Don't move forward until current step works
4. **Screenshot Everything**: For your presentation/report
5. **Keep It Simple**: You can always add features later

---

## 🆘 Troubleshooting

### MLflow Connection Issues
```python
# Make sure your .env has correct values
DATABRICKS_HOST=https://community.cloud.databricks.com
DATABRICKS_TOKEN=your_token_here
```

### Docker Build Fails
```powershell
# Check you're in project root
cd d:\Webdev\MLops
# Build with verbose output
docker build -t car-price-predictor:latest -f docker/Dockerfile . --progress=plain
```

### API Can't Load Model
```python
# Ensure model is in Production or Staging
# In Databricks: Machine Learning → Models → used_car_price_predictor
# Transition version to "Staging"
```

---

## 📚 Next Steps (After 2 Hours)

1. **Deploy to Cloud**: Use Azure AKS, AWS EKS, or GKE
2. **Add Frontend**: React dashboard (templates provided)
3. **Implement A/B Testing**: Compare model versions
4. **Add Monitoring**: Prometheus + Grafana
5. **Feature Store**: Databricks Feature Store integration
6. **AutoML**: Use Databricks AutoML for better models

---

## 🎓 Learning Resources

- [Databricks MLflow Guide](https://docs.databricks.com/mlflow/index.html)
- [MLflow Model Registry](https://mlflow.org/docs/latest/model-registry.html)
- [Docker Documentation](https://docs.docker.com/)
- [Kubernetes Basics](https://kubernetes.io/docs/tutorials/kubernetes-basics/)

---

**Good luck! 🚀 You've got this!**
