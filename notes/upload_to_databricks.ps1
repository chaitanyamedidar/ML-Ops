# Databricks Upload Script - Reads from .env file
# Usage: .\upload_to_databricks.ps1

Write-Host "`n🚀 Databricks Upload Script" -ForegroundColor Green
Write-Host "============================`n" -ForegroundColor Green

# Check if .env file exists
if (!(Test-Path ".env")) {
    Write-Host "❌ Error: .env file not found!" -ForegroundColor Red
    Write-Host "Please create .env file with your credentials" -ForegroundColor Yellow
    exit 1
}

# Load environment variables from .env file
Write-Host "📄 Loading .env file..." -ForegroundColor Cyan
Get-Content .env | ForEach-Object {
    if ($_ -match '^([^=]+)=(.*)$') {
        $key = $matches[1].Trim()
        $value = $matches[2].Trim()
        if ($key -and $value -and !$key.StartsWith('#')) {
            [Environment]::SetEnvironmentVariable($key, $value, 'Process')
        }
    }
}

# Get credentials from environment
$DATABRICKS_HOST = $env:DATABRICKS_HOST
$DATABRICKS_TOKEN = $env:DATABRICKS_TOKEN
$USER_EMAIL = $env:DATABRICKS_USER_EMAIL

# Validate credentials
if (!$DATABRICKS_HOST -or !$DATABRICKS_TOKEN -or !$USER_EMAIL) {
    Write-Host "❌ Error: Missing required environment variables!" -ForegroundColor Red
    Write-Host "Please check your .env file has:" -ForegroundColor Yellow
    Write-Host "  - DATABRICKS_HOST" -ForegroundColor Yellow
    Write-Host "  - DATABRICKS_TOKEN" -ForegroundColor Yellow
    Write-Host "  - DATABRICKS_USER_EMAIL" -ForegroundColor Yellow
    exit 1
}

Write-Host "✅ Credentials loaded" -ForegroundColor Green
Write-Host "   Host: $DATABRICKS_HOST" -ForegroundColor Gray
Write-Host "   User: $USER_EMAIL" -ForegroundColor Gray

# Install Databricks CLI if not installed
Write-Host "`n📦 Checking Databricks CLI..." -ForegroundColor Cyan
try {
    $null = databricks --version 2>&1
    Write-Host "✅ Databricks CLI already installed" -ForegroundColor Green
} catch {
    Write-Host "Installing Databricks CLI..." -ForegroundColor Yellow
    pip install databricks-cli --quiet
    Write-Host "✅ Databricks CLI installed" -ForegroundColor Green
}

# Configure Databricks CLI
Write-Host "`n🔧 Configuring Databricks CLI..." -ForegroundColor Cyan
$env:DATABRICKS_HOST = $DATABRICKS_HOST
$env:DATABRICKS_TOKEN = $DATABRICKS_TOKEN

# Test connection
Write-Host "`n🔌 Testing connection..." -ForegroundColor Cyan
try {
    databricks workspace ls /Users 2>&1 | Out-Null
    Write-Host "✅ Connection successful!" -ForegroundColor Green
} catch {
    Write-Host "❌ Connection failed! Please check your credentials" -ForegroundColor Red
    exit 1
}

# Create workspace directory
Write-Host "`n📁 Creating workspace directory..." -ForegroundColor Cyan
$workspace_path = "/Users/$USER_EMAIL/car-price-prediction"
try {
    databricks workspace mkdirs $workspace_path
    Write-Host "✅ Directory created: $workspace_path" -ForegroundColor Green
} catch {
    Write-Host "⚠️  Directory may already exist (this is OK)" -ForegroundColor Yellow
}

# Upload notebook
Write-Host "`n📤 Uploading notebook..." -ForegroundColor Cyan
$local_notebook = "notebooks\databricks_mlflow_training.py"
$remote_notebook = "$workspace_path/training_notebook"

if (!(Test-Path $local_notebook)) {
    Write-Host "❌ Error: Notebook not found at $local_notebook" -ForegroundColor Red
    exit 1
}

try {
    databricks workspace import -l PYTHON -f SOURCE -o $local_notebook $remote_notebook
    Write-Host "✅ Notebook uploaded successfully!" -ForegroundColor Green
    Write-Host "   Location: $remote_notebook" -ForegroundColor Gray
} catch {
    Write-Host "❌ Failed to upload notebook" -ForegroundColor Red
    Write-Host $_.Exception.Message -ForegroundColor Red
    exit 1
}

# Upload data file if it exists
Write-Host "`n📊 Checking for data file..." -ForegroundColor Cyan
$data_files = Get-ChildItem -Path "data\raw\*.csv" -ErrorAction SilentlyContinue

if ($data_files) {
    $data_file = $data_files[0].FullName
    Write-Host "Found: $data_file" -ForegroundColor Gray
    Write-Host "Uploading to DBFS..." -ForegroundColor Cyan
    
    try {
        databricks fs cp $data_file dbfs:/FileStore/tables/car_data.csv --overwrite
        Write-Host "✅ Data file uploaded successfully!" -ForegroundColor Green
        Write-Host "   Location: dbfs:/FileStore/tables/car_data.csv" -ForegroundColor Gray
    } catch {
        Write-Host "⚠️  Failed to upload data file (you can upload manually)" -ForegroundColor Yellow
    }
} else {
    Write-Host "⚠️  No CSV file found in data\raw\" -ForegroundColor Yellow
    Write-Host "   Download dataset and place in data\raw\ folder" -ForegroundColor Yellow
}

# List uploaded files
Write-Host "`n📋 Verifying upload..." -ForegroundColor Cyan
databricks workspace ls $workspace_path

# Success message
Write-Host "`n=============================" -ForegroundColor Green
Write-Host "✅ UPLOAD COMPLETE!" -ForegroundColor Green
Write-Host "=============================" -ForegroundColor Green

Write-Host "`n📍 Next Steps:" -ForegroundColor Cyan
Write-Host "1. Go to Databricks workspace: $DATABRICKS_HOST" -ForegroundColor White
Write-Host "2. Navigate to: Workspace → Users → $USER_EMAIL → car-price-prediction" -ForegroundColor White
Write-Host "3. Open: training_notebook" -ForegroundColor White
Write-Host "4. Select compute: Serverless Starter Warehouse or Shared Compute" -ForegroundColor White
Write-Host "5. Run all cells! 🚀" -ForegroundColor White

Write-Host "`n💡 Notebook location: $remote_notebook" -ForegroundColor Yellow
Write-Host "💡 Data location: dbfs:/FileStore/tables/car_data.csv" -ForegroundColor Yellow

Write-Host "`n🎉 Happy training!`n" -ForegroundColor Green
