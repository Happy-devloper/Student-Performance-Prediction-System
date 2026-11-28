@echo off
echo Setting up Education AI Student Performance Prediction System
echo ==============================================================

REM Check Python version
python --version
if errorlevel 1 (
    echo Python is not installed. Please install Python 3.9 or later.
    pause
    exit /b 1
)

REM Create virtual environment
echo Creating virtual environment...
python -m venv venv
if errorlevel 1 (
    echo Failed to create virtual environment.
    pause
    exit /b 1
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing dependencies...
pip install --upgrade pip
pip install -r requirements_minimal.txt
if errorlevel 1 (
    echo Failed to install dependencies.
    pause
    exit /b 1
)

REM Create necessary directories
echo Creating project directories...
mkdir data 2>nul
mkdir models 2>nul
mkdir notebooks 2>nul

REM Generate sample data
echo Generating sample data...
python -c "import sys; sys.path.append('src'); from data.load_data import StudentDataLoader; loader = StudentDataLoader(); df = loader.create_sample_data(100); loader.save_data(df, 'data/sample_students.csv'); print('Sample data created: data/sample_students.csv')"

echo.
echo Setup complete!
echo.
echo To run the application:
echo 1. Activate virtual environment: venv\Scripts\activate.bat
echo 2. Run Streamlit app: streamlit run app/app.py
echo.
echo To explore data:
echo 1. Start Jupyter: jupyter notebook notebooks/01_data_exploration.ipynb
echo.
pause