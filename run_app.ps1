# Run script for Education AI Student Performance Prediction System

Write-Host "Running Education AI Student Performance Prediction System" -ForegroundColor Green
Write-Host "==========================================================" -ForegroundColor Green

# Check if we're in the right directory
if (-not (Test-Path "app\app.py")) {
    Write-Host "Error: app/app.py not found!" -ForegroundColor Red
    Write-Host "You need to run this from the student-performance-predictor directory." -ForegroundColor Yellow
    Write-Host "Current directory: $(Get-Location)" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Please run: cd student-performance-predictor" -ForegroundColor Cyan
    Read-Host "Press Enter to exit"
    exit 1
}

# Activate virtual environment if it exists
if (Test-Path "venv\Scripts\Activate.ps1") {
    Write-Host "Activating virtual environment..." -ForegroundColor Yellow
    .\venv\Scripts\Activate.ps1
} else {
    Write-Host "Virtual environment not found." -ForegroundColor Red
    Write-Host "Run .\setup.ps1 first to set up the project." -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

# Run the Streamlit app
Write-Host "Starting Streamlit application..." -ForegroundColor Cyan
Write-Host ""
Write-Host "The app will open in your browser at http://localhost:8501" -ForegroundColor Cyan
Write-Host "Press Ctrl+C to stop the application." -ForegroundColor Cyan
Write-Host ""
streamlit run app/app.py