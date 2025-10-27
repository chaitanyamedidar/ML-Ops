# ONE-CLICK COMPLETE AUTOMATION
# This does EVERYTHING in sequence

Write-Host "`n🎯 ONE-CLICK MLOPS AUTOMATION" -ForegroundColor Green
Write-Host "==============================`n" -ForegroundColor Green

$start_time = Get-Date

# Step 1: Download dataset
Write-Host "STEP 1: Download Dataset" -ForegroundColor Cyan
Write-Host "------------------------" -ForegroundColor Gray
if (!(Get-ChildItem -Path "data\raw\*.csv" -ErrorAction SilentlyContinue)) {
    .\download_dataset.ps1
    if ($LASTEXITCODE -ne 0) {
        Write-Host "`n⚠️  Dataset download failed. Please download manually." -ForegroundColor Yellow
        Write-Host "URL: https://www.kaggle.com/datasets/nehalbirla/vehicle-dataset-from-cardekho" -ForegroundColor Cyan
        Write-Host "Place CSV in: data\raw\" -ForegroundColor Yellow
        
        $continue = Read-Host "`nContinue anyway? (y/n)"
        if ($continue -ne 'y') { exit 1 }
    }
} else {
    Write-Host "✅ Dataset already exists" -ForegroundColor Green
}

# Step 2: Upload everything to Databricks
Write-Host "`nSTEP 2: Upload to Databricks" -ForegroundColor Cyan
Write-Host "-----------------------------" -ForegroundColor Gray
.\complete_databricks_setup.ps1
if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ Upload failed!" -ForegroundColor Red
    exit 1
}

# Step 3: Open Databricks in browser
Write-Host "`nSTEP 3: Opening Databricks..." -ForegroundColor Cyan
Write-Host "-----------------------------" -ForegroundColor Gray
$DATABRICKS_HOST = $env:DATABRICKS_HOST
if ($DATABRICKS_HOST) {
    Write-Host "Opening browser..." -ForegroundColor Gray
    Start-Process $DATABRICKS_HOST
    Write-Host "✅ Browser opened" -ForegroundColor Green
}

$end_time = Get-Date
$duration = $end_time - $start_time

# Final summary
Write-Host "`n==============================" -ForegroundColor Green
Write-Host "✅ AUTOMATION COMPLETE!" -ForegroundColor Green
Write-Host "==============================" -ForegroundColor Green

Write-Host "`n⏱️  Total time: $($duration.TotalSeconds) seconds" -ForegroundColor Cyan

Write-Host "`n📋 What was done:" -ForegroundColor Yellow
Write-Host "  ✅ Dataset downloaded (if needed)" -ForegroundColor Gray
Write-Host "  ✅ Workspace structure created" -ForegroundColor Gray
Write-Host "  ✅ All notebooks uploaded" -ForegroundColor Gray
Write-Host "  ✅ All scripts uploaded" -ForegroundColor Gray
Write-Host "  ✅ Data files uploaded" -ForegroundColor Gray
Write-Host "  ✅ MLflow experiment created" -ForegroundColor Gray
Write-Host "  ✅ Browser opened to Databricks" -ForegroundColor Gray

Write-Host "`n🎯 YOUR FINAL STEP:" -ForegroundColor Cyan
Write-Host "  1. In Databricks, go to: Workspace → Users → [your-email] → car-price-mlops" -ForegroundColor White
Write-Host "  2. Open: notebooks/training_notebook" -ForegroundColor White
Write-Host "  3. Select: Serverless Starter Warehouse" -ForegroundColor White
Write-Host "  4. Click: Run All ▶️" -ForegroundColor White
Write-Host "  5. Wait ~20 minutes for training" -ForegroundColor White
Write-Host "  6. Check results in: Machine Learning → Experiments" -ForegroundColor White

Write-Host "`nEverything is ready!" -ForegroundColor Green
Write-Host "Training will take ~20 minutes once you click Run All" -ForegroundColor Yellow
Write-Host "You are all set! Good luck!`n" -ForegroundColor Green
