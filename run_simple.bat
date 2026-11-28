@echo off
echo ===========================================================
echo EDUCATION AI STUDENT PERFORMANCE PREDICTION SYSTEM
echo Simple Offline Version
echo ===========================================================
echo.
echo This version works without installing any dependencies!
echo.

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH.
    echo Please install Python 3.6 or later.
    pause
    exit /b 1
)

echo Running the application...
echo.
echo Features:
echo - Generate sample student data
echo - Load CSV files
echo - Analyze students for risk factors
echo - Save results to files
echo.
echo Press Ctrl+C to exit at any time.
echo.

REM Run the simple application
python app/app_simple.py

pause