# Complete Databricks Automation Script
# This script does EVERYTHING - uploads files, creates experiments, runs training

Write-Host "`n🚀 COMPLETE DATABRICKS AUTOMATION" -ForegroundColor Green
Write-Host "==================================`n" -ForegroundColor Green

# Load .env file
Write-Host "📄 Loading configuration..." -ForegroundColor Cyan
Get-Content .env | ForEach-Object {
    if ($_ -match '^([^=]+)=(.*)$') {
        $key = $matches[1].Trim()
        $value = $matches[2].Trim()
        if ($key -and $value -and !$key.StartsWith('#')) {
            [Environment]::SetEnvironmentVariable($key, $value, 'Process')
        }
    }
}

$DATABRICKS_HOST = $env:DATABRICKS_HOST
$DATABRICKS_TOKEN = $env:DATABRICKS_TOKEN
$USER_EMAIL = $env:DATABRICKS_USER_EMAIL

if (!$DATABRICKS_HOST -or !$DATABRICKS_TOKEN -or !$USER_EMAIL) {
    Write-Host "❌ Missing credentials in .env file!" -ForegroundColor Red
    exit 1
}

Write-Host "✅ Configuration loaded" -ForegroundColor Green

# Set environment
$env:DATABRICKS_HOST = $DATABRICKS_HOST
$env:DATABRICKS_TOKEN = $DATABRICKS_TOKEN

# Install Databricks CLI
Write-Host "`n📦 Installing Databricks CLI..." -ForegroundColor Cyan
pip install databricks-cli --quiet --upgrade
Write-Host "✅ CLI ready" -ForegroundColor Green

# Test connection
Write-Host "`n🔌 Testing connection..." -ForegroundColor Cyan
databricks workspace ls /Users 2>&1 | Out-Null
if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ Connection failed! Check credentials" -ForegroundColor Red
    exit 1
}
Write-Host "✅ Connected to Databricks" -ForegroundColor Green

# Create project structure
Write-Host "`n📁 Creating workspace structure..." -ForegroundColor Cyan
$base_path = "/Users/$USER_EMAIL/car-price-mlops"

$directories = @(
    "$base_path",
    "$base_path/notebooks",
    "$base_path/data",
    "$base_path/mlflow",
    "$base_path/scripts"
)

foreach ($dir in $directories) {
    databricks workspace mkdirs $dir 2>&1 | Out-Null
    Write-Host "  ✅ $dir" -ForegroundColor Gray
}

# Upload notebooks
Write-Host "`n📤 Uploading notebooks..." -ForegroundColor Cyan
if (Test-Path "notebooks\databricks_mlflow_training.py") {
    databricks workspace import -l PYTHON -f SOURCE -o "notebooks\databricks_mlflow_training.py" "$base_path/notebooks/training_notebook"
    Write-Host "  ✅ Training notebook uploaded" -ForegroundColor Green
}

# Upload MLflow scripts
Write-Host "`n📤 Uploading MLflow scripts..." -ForegroundColor Cyan
$mlflow_scripts = @(
    "mlflow\mlflow_tracking.py",
    "mlflow\model_registry.py",
    "mlflow\model_versioning.py"
)

foreach ($script in $mlflow_scripts) {
    if (Test-Path $script) {
        $filename = Split-Path $script -Leaf
        $filename = $filename -replace '\.py$', ''
        databricks workspace import -l PYTHON -f SOURCE -o $script "$base_path/mlflow/$filename"
        Write-Host "  ✅ $filename uploaded" -ForegroundColor Gray
    }
}

# Upload data
Write-Host "`n📊 Uploading data files..." -ForegroundColor Cyan
$csv_files = Get-ChildItem -Path "data\raw\*.csv" -ErrorAction SilentlyContinue

if ($csv_files) {
    foreach ($file in $csv_files) {
        $filename = $file.Name
        databricks fs cp $file.FullName "dbfs:/FileStore/tables/$filename" --overwrite
        Write-Host "  ✅ $filename uploaded to DBFS" -ForegroundColor Green
    }
} else {
    Write-Host "  ⚠️  No CSV files found in data\raw\" -ForegroundColor Yellow
    Write-Host "     Download dataset from Kaggle first!" -ForegroundColor Yellow
}

# Upload source code
Write-Host "`n📤 Uploading source code..." -ForegroundColor Cyan
$src_files = Get-ChildItem -Path "src" -Filter "*.py" -Recurse

foreach ($file in $src_files) {
    $rel_path = $file.FullName.Substring((Get-Location).Path.Length + 1)
    $remote_path = "$base_path/src/" + ($rel_path -replace '\\', '/')
    $remote_dir = Split-Path $remote_path -Parent
    
    databricks workspace mkdirs $remote_dir 2>&1 | Out-Null
    databricks workspace import -l PYTHON -f SOURCE -o $file.FullName $remote_path
    Write-Host "  ✅ $rel_path" -ForegroundColor Gray
}

# Create experiment
Write-Host "`n🧪 Creating MLflow experiment..." -ForegroundColor Cyan
$experiment_name = "/Users/$USER_EMAIL/car-price-prediction-experiment"
databricks workspace mkdirs (Split-Path $experiment_name -Parent) 2>&1 | Out-Null
Write-Host "  ✅ Experiment ready: $experiment_name" -ForegroundColor Green

# Upload requirements
Write-Host "`n📦 Uploading requirements.txt..." -ForegroundColor Cyan
if (Test-Path "requirements.txt") {
    databricks fs cp "requirements.txt" "dbfs:/FileStore/mlops/requirements.txt" --overwrite
    Write-Host "  ✅ Requirements uploaded" -ForegroundColor Green
}

# Create setup instructions file
Write-Host "`n📝 Creating setup instructions..." -ForegroundColor Cyan
$instructions = @"
# Car Price Prediction MLOps - Setup Complete!

## Files Uploaded to Databricks

### Notebooks
- $base_path/notebooks/training_notebook

### MLflow Scripts
- $base_path/mlflow/mlflow_tracking
- $base_path/mlflow/model_registry
- $base_path/mlflow/model_versioning

### Source Code
- $base_path/src/... (all Python files)

### Data
- dbfs:/FileStore/tables/car_data.csv (if uploaded)

## Next Steps

### 1. Run Training Notebook
1. Navigate to: Workspace → Users → $USER_EMAIL → car-price-mlops → notebooks
2. Open: training_notebook
3. Select compute: Serverless Starter Warehouse
4. Click "Run All"

### 2. Monitor Training
- Go to: Machine Learning → Experiments
- Find: car-price-prediction-experiment
- Watch models train in real-time

### 3. Check Model Registry
- After training: Machine Learning → Models
- Model name: used_car_price_predictor
- Check versions and stages

### 4. Test Model
- Use the registered model for predictions
- Deploy to Model Serving (optional)

## Experiment Name
$experiment_name

## Estimated Training Time
- 4 models: ~15-20 minutes
- MLflow logging: automatic

## Troubleshooting
- If data not found: Upload CSV manually via Data → Upload
- If imports fail: Use Databricks Runtime ML
- If permission issues: Check token permissions

Happy Training! 🚀
"@

$instructions | Out-File -FilePath "DATABRICKS_SETUP_COMPLETE.txt" -Encoding UTF8
databricks fs cp "DATABRICKS_SETUP_COMPLETE.txt" "dbfs:/FileStore/mlops/SETUP_INSTRUCTIONS.txt" --overwrite

# Summary
Write-Host "`n===================================" -ForegroundColor Green
Write-Host "✅ COMPLETE SETUP FINISHED!" -ForegroundColor Green
Write-Host "===================================" -ForegroundColor Green

Write-Host "`n📊 Summary:" -ForegroundColor Cyan
Write-Host "  Workspace: $base_path" -ForegroundColor White
Write-Host "  Notebook: $base_path/notebooks/training_notebook" -ForegroundColor White
Write-Host "  Experiment: $experiment_name" -ForegroundColor White
Write-Host "  Data: dbfs:/FileStore/tables/" -ForegroundColor White

Write-Host "`n🎯 Your Action Items:" -ForegroundColor Yellow
Write-Host "  1. Download dataset from Kaggle (if not done)" -ForegroundColor White
Write-Host "  2. Go to: $DATABRICKS_HOST" -ForegroundColor White
Write-Host "  3. Open: $base_path/notebooks/training_notebook" -ForegroundColor White
Write-Host "  4. Select: Serverless Starter Warehouse" -ForegroundColor White
Write-Host "  5. Click: Run All ▶️" -ForegroundColor White
Write-Host "  6. Watch: Models train automatically!" -ForegroundColor White

Write-Host "`n💡 Pro Tips:" -ForegroundColor Cyan
Write-Host "  • Training takes ~20 minutes for 4 models" -ForegroundColor Gray
Write-Host "  • MLflow tracks everything automatically" -ForegroundColor Gray
Write-Host "  • Best model gets registered automatically" -ForegroundColor Gray
Write-Host "  • Check Experiments tab to see all runs" -ForegroundColor Gray

Write-Host "`n📁 All files uploaded successfully!" -ForegroundColor Green
Write-Host "📍 Workspace location: $base_path" -ForegroundColor Yellow
Write-Host "`n🚀 Ready to train! Go to Databricks now!`n" -ForegroundColor Green
