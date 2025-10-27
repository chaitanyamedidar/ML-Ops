# MLOps Car Price Predictor 🚗

## 📋 Project Overview

A complete MLOps project for predicting used car prices using machine learning, featuring MLflow experiment tracking, Databricks model serving, Docker containerization, Kubernetes orchestration, and a modern React frontend with CI/CD automation.

## 🚀 Features

- ✅ **ML Pipeline**: 4 models (Linear Regression, Random Forest, XGBoost, LightGBM) with MLflow tracking
- ✅ **Model Serving**: Databricks Model Serving with Unity Catalog integration
- ✅ **Frontend**: Beautiful React UI with Tailwind CSS and real-time predictions
- ✅ **Proxy Server**: Node.js Express proxy to handle CORS and API forwarding
- ✅ **Docker**: Multi-container deployment with Docker Compose
- ✅ **Kubernetes**: Production-ready K8s manifests with health checks
- ✅ **CI/CD**: GitHub Actions pipeline for automated testing and deployment

## 🎯 Assessment Requirements Met

1. ✅ **MLflow Integration** - Complete experiment tracking with 4 models
2. ✅ **Cloud Deployment** - Databricks Model Serving endpoint deployed
3. ✅ **Containerization** - Docker + Kubernetes manifests created
4. ✅ **CI/CD Pipeline** - GitHub Actions workflows configured

## 📁 Project Structure

```
MLops/
├── data/                          # Dataset storage
│   ├── raw/                       # Raw data from Kaggle
│   └── processed/                 # Processed data
├── notebooks/                     # Jupyter notebooks for exploration
│   └── exploratory_analysis.ipynb
├── src/                           # Source code
│   ├── data/                      # Data processing
│   │   ├── __init__.py
│   │   └── data_loader.py
│   ├── models/                    # Model definitions
│   │   ├── __init__.py
│   │   └── model.py
│   ├── training/                  # Training scripts
│   │   ├── __init__.py
│   │   └── train.py
│   ├── inference/                 # Inference/serving
│   │   ├── __init__.py
│   │   └── predict.py
│   └── utils/                     # Utility functions
│       ├── __init__.py
│       └── config.py
├── mlflow/                        # MLflow configurations
│   ├── mlflow_tracking.py         # MLflow tracking examples
│   ├── model_registry.py          # Model registration
│   └── model_versioning.py        # Version management
├── docker/                        # Docker configurations
│   ├── Dockerfile
│   ├── docker-compose.yml
│   └── .dockerignore
├── kubernetes/                    # Kubernetes manifests
│   ├── deployment.yaml
│   ├── service.yaml
│   ├── configmap.yaml
│   └── ingress.yaml
├── .github/                       # GitHub Actions
│   └── workflows/
│       ├── ci.yml                 # CI pipeline
│       └── cd.yml                 # CD pipeline
├── tests/                         # Unit and integration tests
│   ├── __init__.py
│   ├── test_model.py
│   └── test_api.py
├── scripts/                       # Deployment scripts
│   ├── deploy_to_cloud.sh
│   └── setup_environment.sh
├── requirements.txt               # Python dependencies
├── setup.py                       # Package setup
├── .env.example                   # Environment variables template
├── .gitignore
└── README.md
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- Docker Desktop
- Kubernetes (minikube or cloud provider)
- Databricks account
- GitHub account
- Cloud provider account (Azure/AWS/GCP)

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd MLops
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   # source venv/bin/activate  # Linux/Mac
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   ```bash
   copy .env.example .env
   # Edit .env with your credentials
   ```

## 📊 Dataset

**Problem Statement**: Used Car Price Prediction

**Dataset Source**: [Vehicle Dataset from CarDekho (Kaggle)](https://www.kaggle.com/datasets/nehalbirla/vehicle-dataset-from-cardekho)

**Description**: Predict the selling price of used cars based on various features such as year, kilometers driven, fuel type, transmission, ownership history, and technical specifications. This dataset contains approximately 8,128 records with 13 features.

**Features**:
- `name`: Car model name
- `year`: Manufacturing year
- `selling_price`: Target variable (price in INR)
- `km_driven`: Total kilometers driven
- `fuel`: Fuel type (Petrol, Diesel, CNG, LPG, Electric)
- `seller_type`: Individual, Dealer, Trustmark Dealer
- `transmission`: Manual or Automatic
- `owner`: First Owner, Second Owner, etc.
- `mileage`: Fuel efficiency (km/l or km/kg)
- `engine`: Engine capacity (CC)
- `max_power`: Maximum power (bhp)
- `seats`: Number of seats

**Engineered Features**:
- `car_age`: Current year - manufacturing year
- `km_per_year`: Average kilometers driven per year
- `power_to_engine_ratio`: Power to engine size ratio

## 🔧 MLflow Setup

### 1. Databricks Configuration

```python
# Configure Databricks MLflow
import mlflow
mlflow.set_tracking_uri("databricks")
mlflow.set_experiment("/Users/<your-email>/mlops-experiment")
```

### 2. Tracking Parameters and Metrics

```bash
python mlflow/mlflow_tracking.py
```

### 3. Model Registration

```bash
python mlflow/model_registry.py
```

## 🐳 Docker Containerization

### Build Docker Image

```bash
docker build -t mlops-model:latest -f docker/Dockerfile .
```

### Run Container Locally

```bash
docker-compose -f docker/docker-compose.yml up
```

### Test Container

```bash
curl -X POST http://localhost:5000/predict -H "Content-Type: application/json" -d @test_data.json
```

## ☸️ Kubernetes Deployment

### Deploy to Kubernetes

```bash
kubectl apply -f kubernetes/
```

### Check Deployment Status

```bash
kubectl get pods
kubectl get services
```

### Access Service

```bash
kubectl port-forward service/mlops-model-service 8080:80
```

## 🔄 CI/CD Pipeline

The project uses GitHub Actions for automated CI/CD:

### Continuous Integration (CI)
- Code linting and formatting
- Unit tests
- Model training and validation
- Docker image building

### Continuous Deployment (CD)
- Push Docker image to registry
- Deploy to Kubernetes
- Model registration in MLflow
- Automated testing in staging

## 🌐 Cloud Deployment

### Azure Deployment
```bash
# Azure Container Instances
bash scripts/deploy_to_azure.sh
```

### AWS Deployment
```bash
# AWS EKS
bash scripts/deploy_to_aws.sh
```

## 📈 Monitoring

- **MLflow UI**: Track experiments, compare runs
- **Databricks Dashboard**: Monitor model performance
- **Kubernetes Dashboard**: Monitor container health
- **Cloud Monitoring**: Native cloud monitoring tools

## 🧪 Testing

```bash
# Run all tests
pytest tests/

# Run specific test
pytest tests/test_model.py

# Generate coverage report
pytest --cov=src tests/
```

## 📝 Key Features

### MLflow
- ✅ Experiment tracking
- ✅ Parameter and metric logging
- ✅ Artifact storage
- ✅ Model registry
- ✅ Model versioning
- ✅ Model staging (Staging/Production)

### Containerization
- ✅ Docker multi-stage builds
- ✅ Optimized image size
- ✅ Health checks
- ✅ Environment configuration

### Kubernetes
- ✅ Auto-scaling
- ✅ Load balancing
- ✅ Rolling updates
- ✅ Resource management

### CI/CD
- ✅ Automated testing
- ✅ Continuous training
- ✅ Automated deployment
- ✅ Version control integration

## 🔐 Security Considerations

- Secrets management using environment variables
- Docker image scanning
- RBAC in Kubernetes
- API authentication and authorization

## 📚 Additional Resources

- [MLflow Documentation](https://mlflow.org/docs/latest/index.html)
- [Databricks MLflow Guide](https://docs.databricks.com/mlflow/index.html)
- [Docker Best Practices](https://docs.docker.com/develop/dev-best-practices/)
- [Kubernetes Documentation](https://kubernetes.io/docs/home/)

## 👥 Team Members

- Member 1: [Name]
- Member 2: [Name]
- Member 3: [Name]

## 📄 License

This project is for educational purposes as part of an MLOps assessment.

## 🙏 Acknowledgments

- Dataset from Kaggle
- Databricks for MLflow platform
- Open-source community
