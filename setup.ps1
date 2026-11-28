# Setup script for Education AI Student Performance Prediction System

Write-Host "Setting up Education AI Student Performance Prediction System" -ForegroundColor Green
Write-Host "==============================================================" -ForegroundColor Green

# Check Python version
try {
    $pythonVersion = (python --version 2>&1)
    Write-Host "Python version: $pythonVersion" -ForegroundColor Cyan
} catch {
    Write-Host "Python is not installed. Please install Python 3.9 or later." -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

# Create virtual environment
Write-Host "Creating virtual environment..." -ForegroundColor Yellow
python -m venv venv
if ($LASTEXITCODE -ne 0) {
    Write-Host "Failed to create virtual environment." -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

# Activate virtual environment
Write-Host "Activating virtual environment..." -ForegroundColor Yellow
.\venv\Scripts\Activate.ps1

# Install dependencies
Write-Host "Installing dependencies..." -ForegroundColor Yellow
pip install --upgrade pip
pip install -r requirements_minimal.txt
if ($LASTEXITCODE -ne 0) {
    Write-Host "Failed to install dependencies." -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

# Create necessary directories
Write-Host "Creating project directories..." -ForegroundColor Yellow
New-Item -ItemType Directory -Force -Path "data", "models", "notebooks" | Out-Null

# Generate sample data
Write-Host "Generating sample data..." -ForegroundColor Yellow
python -c "
import sys
sys.path.append('src')
from data.load_data import StudentDataLoader
loader = StudentDataLoader()
df = loader.create_sample_data(100)
loader.save_data(df, 'data/sample_students.csv')
print('Sample data created: data/sample_students.csv')
"

Write-Host "`nSetup complete!" -ForegroundColor Green
Write-Host "`nTo run the application:" -ForegroundColor Cyan
Write-Host "1. Activate virtual environment: .\venv\Scripts\Activate.ps1"
Write-Host "2. Run Streamlit app: streamlit run app/app.py"
Write-Host "`nTo explore data:" -ForegroundColor Cyan
Write-Host "1. Start Jupyter: jupyter notebook notebooks/01_data_exploration.ipynb"
Write-Host "`nTo train a model:" -ForegroundColor Cyan
Write-Host "1. Run: python -c `"from src.models.train import test_model; test_model()`""
Write-Host "`nPress Enter to exit..." -ForegroundColor Gray
Read-Host