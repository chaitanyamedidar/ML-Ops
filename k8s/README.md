# Kubernetes Deployment Guide

## Prerequisites
- Docker Desktop with Kubernetes enabled
- kubectl CLI installed
- Docker images built

## Step 1: Build Docker Images

```powershell
# Build proxy server image
docker build -t car-price-proxy:latest -f Dockerfile.proxy .

# Build frontend image
cd frontend
docker build -t car-price-frontend:latest .
cd ..
```

## Step 2: Apply Kubernetes Manifests

```powershell
# Create secret for Databricks credentials
kubectl apply -f k8s/secret.yaml

# Deploy proxy server
kubectl apply -f k8s/proxy-deployment.yaml

# Deploy frontend
kubectl apply -f k8s/frontend-deployment.yaml

# Create ingress (optional)
kubectl apply -f k8s/ingress.yaml
```

## Step 3: Verify Deployment

```powershell
# Check pods
kubectl get pods

# Check services
kubectl get services

# Check deployment status
kubectl get deployments

# View logs
kubectl logs -l app=car-price-proxy
kubectl logs -l app=car-price-frontend
```

## Step 4: Access the Application

```powershell
# Get the frontend service URL
kubectl get service car-price-frontend-service

# For LoadBalancer type (with external IP)
# Access via: http://<EXTERNAL-IP>

# For local testing (port-forward)
kubectl port-forward service/car-price-frontend-service 8080:80
# Access via: http://localhost:8080
```

## Useful Commands

```powershell
# Scale deployments
kubectl scale deployment car-price-proxy --replicas=3
kubectl scale deployment car-price-frontend --replicas=3

# Update deployment (rolling update)
kubectl set image deployment/car-price-proxy proxy=car-price-proxy:v2

# Check health
kubectl describe pod <pod-name>

# Delete everything
kubectl delete -f k8s/
```

## Architecture

```
┌─────────────────────────────────────────────┐
│           Kubernetes Cluster                │
│                                             │
│  ┌──────────────────────────────────────┐  │
│  │  Ingress (nginx)                     │  │
│  │  car-price-predictor.local           │  │
│  └──────┬──────────────────────┬────────┘  │
│         │                      │            │
│  ┌──────▼──────┐      ┌────────▼────────┐  │
│  │  Frontend   │      │   Proxy Server  │  │
│  │  Service    │      │   Service       │  │
│  │  (LoadBal)  │      │   (ClusterIP)   │  │
│  └──────┬──────┘      └────────┬────────┘  │
│         │                      │            │
│  ┌──────▼──────┐      ┌────────▼────────┐  │
│  │  Frontend   │      │   Proxy         │  │
│  │  Pods (x2)  │      │   Pods (x2)     │  │
│  │  (Nginx)    │      │   (Node.js)     │  │
│  └─────────────┘      └────────┬────────┘  │
│                                │            │
└────────────────────────────────┼────────────┘
                                 │
                     ┌───────────▼───────────┐
                     │   Databricks          │
                     │   Model Endpoint      │
                     └───────────────────────┘
```
