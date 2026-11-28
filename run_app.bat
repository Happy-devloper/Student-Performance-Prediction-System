@echo off
echo Running Education AI Student Performance Prediction System
echo ===========================================================

REM Check if we're in the right directory
if not exist "app\app.py" (
    echo Error: app/app.py not found!
    echo You need to run this from the student-performance-predictor directory.
    echo Current directory: %CD%
    echo.
    echo Please run: cd student-performance-predictor
    pause
    exit /b 1
)

REM Activate virtual environment if it exists
if exist "venv\Scripts\activate.bat" (
    echo Activating virtual environment...
    call venv\Scripts\activate.bat
) else (
    echo Virtual environment not found.
    echo Run .\setup.bat first to set up the project.
    pause
    exit /b 1
)

REM Run the Streamlit app
echo Starting Streamlit application...
echo.
echo The app will open in your browser at http://localhost:8501
echo Press Ctrl+C to stop the application.
echo.
streamlit run app/app.py

pause