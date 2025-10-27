# PowerShell Setup Script for MLOps Project

Write-Host "🚀 MLOps Project Setup Script" -ForegroundColor Green
Write-Host "================================`n" -ForegroundColor Green

# Check Python installation
Write-Host "1️⃣ Checking Python installation..." -ForegroundColor Cyan
try {
    $pythonVersion = python --version
    Write-Host "   ✅ $pythonVersion found" -ForegroundColor Green
} catch {
    Write-Host "   ❌ Python not found. Please install Python 3.9+" -ForegroundColor Red
    exit 1
}

# Create virtual environment
Write-Host "`n2️⃣ Creating virtual environment..." -ForegroundColor Cyan
if (Test-Path "venv") {
    Write-Host "   ℹ️  Virtual environment already exists" -ForegroundColor Yellow
} else {
    python -m venv venv
    Write-Host "   ✅ Virtual environment created" -ForegroundColor Green
}

# Activate virtual environment
Write-Host "`n3️⃣ Activating virtual environment..." -ForegroundColor Cyan
& .\venv\Scripts\Activate.ps1
Write-Host "   ✅ Virtual environment activated" -ForegroundColor Green

# Install dependencies
Write-Host "`n4️⃣ Installing dependencies..." -ForegroundColor Cyan
pip install --upgrade pip
pip install -r requirements.txt
Write-Host "   ✅ Dependencies installed" -ForegroundColor Green

# Create .env file
Write-Host "`n5️⃣ Setting up environment variables..." -ForegroundColor Cyan
if (Test-Path ".env") {
    Write-Host "   ℹ️  .env file already exists" -ForegroundColor Yellow
} else {
    Copy-Item .env.example .env
    Write-Host "   ✅ .env file created from template" -ForegroundColor Green
    Write-Host "   ⚠️  Please edit .env with your Databricks credentials!" -ForegroundColor Yellow
}

# Check Docker
Write-Host "`n6️⃣ Checking Docker installation..." -ForegroundColor Cyan
try {
    $dockerVersion = docker --version
    Write-Host "   ✅ $dockerVersion found" -ForegroundColor Green
} catch {
    Write-Host "   ⚠️  Docker not found (optional for local development)" -ForegroundColor Yellow
}

# Create directories if they don't exist
Write-Host "`n7️⃣ Ensuring directory structure..." -ForegroundColor Cyan
$directories = @("data/raw", "data/processed", "models", "logs", "mlflow_artifacts")
foreach ($dir in $directories) {
    if (!(Test-Path $dir)) {
        New-Item -ItemType Directory -Path $dir -Force | Out-Null
        Write-Host "   ✅ Created $dir" -ForegroundColor Green
    }
}

# Initialize git if not already
Write-Host "`n8️⃣ Checking Git repository..." -ForegroundColor Cyan
if (!(Test-Path ".git")) {
    git init
    Write-Host "   ✅ Git repository initialized" -ForegroundColor Green
} else {
    Write-Host "   ℹ️  Git repository already exists" -ForegroundColor Yellow
}

Write-Host "`n================================" -ForegroundColor Green
Write-Host "✅ Setup Complete!" -ForegroundColor Green
Write-Host "================================`n" -ForegroundColor Green

Write-Host "📋 Next Steps:" -ForegroundColor Cyan
Write-Host "1. Download dataset from Kaggle and place in data/raw/" -ForegroundColor White
Write-Host "2. Edit .env file with your Databricks credentials" -ForegroundColor White
Write-Host "3. Run: python src/data/data_loader.py (to test data loading)" -ForegroundColor White
Write-Host "4. Upload notebook to Databricks: notebooks/databricks_mlflow_training.py" -ForegroundColor White
Write-Host "5. Run: python src/inference/predict.py (to start API)" -ForegroundColor White

Write-Host "`n📚 Documentation:" -ForegroundColor Cyan
Write-Host "- README.md        : Complete project documentation" -ForegroundColor White
Write-Host "- QUICKSTART.md    : 2-hour implementation guide" -ForegroundColor White
Write-Host "- PROJECT_SUMMARY.md: Project structure overview" -ForegroundColor White

Write-Host "`n🎯 Happy coding! 🚀`n" -ForegroundColor Green
