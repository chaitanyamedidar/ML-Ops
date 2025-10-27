# Download Kaggle Dataset Automatically
# Run this first if you don't have the dataset yet

Write-Host "`n📥 Kaggle Dataset Downloader" -ForegroundColor Green
Write-Host "============================`n" -ForegroundColor Green

# Check if kaggle CLI is installed
Write-Host "📦 Checking Kaggle CLI..." -ForegroundColor Cyan
try {
    kaggle --version | Out-Null
    Write-Host "✅ Kaggle CLI found" -ForegroundColor Green
} catch {
    Write-Host "Installing Kaggle CLI..." -ForegroundColor Yellow
    pip install kaggle --quiet
    Write-Host "✅ Kaggle CLI installed" -ForegroundColor Green
}

# Check for Kaggle credentials
$kaggle_json = "$env:USERPROFILE\.kaggle\kaggle.json"
if (!(Test-Path $kaggle_json)) {
    Write-Host "`n⚠️  Kaggle credentials not found!" -ForegroundColor Yellow
    Write-Host "`nTo download datasets, you need to:" -ForegroundColor Cyan
    Write-Host "1. Go to: https://www.kaggle.com/settings/account" -ForegroundColor White
    Write-Host "2. Scroll to: API section" -ForegroundColor White
    Write-Host "3. Click: Create New Token" -ForegroundColor White
    Write-Host "4. Download: kaggle.json" -ForegroundColor White
    Write-Host "5. Place it at: $env:USERPROFILE\.kaggle\kaggle.json" -ForegroundColor White
    Write-Host "`nOr manually download from:" -ForegroundColor Cyan
    Write-Host "https://www.kaggle.com/datasets/nehalbirla/vehicle-dataset-from-cardekho" -ForegroundColor Yellow
    Write-Host "And place CSV in: data\raw\" -ForegroundColor Yellow
    exit 1
}

# Create data directory
Write-Host "`n📁 Creating data directory..." -ForegroundColor Cyan
New-Item -ItemType Directory -Force -Path "data\raw" | Out-Null

# Download dataset
Write-Host "`n📥 Downloading dataset from Kaggle..." -ForegroundColor Cyan
Write-Host "Dataset: Vehicle Dataset from CarDekho" -ForegroundColor Gray

try {
    # Download the dataset
    kaggle datasets download -d nehalbirla/vehicle-dataset-from-cardekho -p "data\raw" --unzip
    
    Write-Host "✅ Dataset downloaded successfully!" -ForegroundColor Green
    
    # List downloaded files
    Write-Host "`n📄 Downloaded files:" -ForegroundColor Cyan
    Get-ChildItem "data\raw\*.csv" | ForEach-Object {
        Write-Host "  ✅ $($_.Name) ($([math]::Round($_.Length/1MB, 2)) MB)" -ForegroundColor Gray
    }
    
    Write-Host "`n🎉 Ready to upload to Databricks!" -ForegroundColor Green
    Write-Host "Run: .\complete_databricks_setup.ps1" -ForegroundColor Yellow
    
} catch {
    Write-Host "❌ Error downloading dataset" -ForegroundColor Red
    Write-Host "Please download manually from:" -ForegroundColor Yellow
    Write-Host "https://www.kaggle.com/datasets/nehalbirla/vehicle-dataset-from-cardekho" -ForegroundColor Cyan
}
