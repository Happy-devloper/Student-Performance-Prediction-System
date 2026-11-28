# Education AI Student Performance Prediction System
# Offline Version

## Quick Start (No Installation Needed!)

### Option 1: Run the Simple Version (Recommended)
```bash
# Just run this - no dependencies needed!
.\run_simple.bat
```

### Option 2: Run with Python directly
```bash
python app/app_simple.py
```

## Features of the Offline Version

### ✅ **Works Immediately:**
- No internet connection required
- No package installation needed
- Uses only built-in Python libraries

### ✅ **Core Functionality:**
1. **Generate Sample Data** - Create synthetic student datasets
2. **Load CSV Files** - Import your own student data
3. **Analyze Students** - Identify at-risk students using rules
4. **View Results** - See detailed analysis reports
5. **Export Results** - Save to JSON and CSV files

### ✅ **Analysis Rules:**
The system identifies at-risk students based on:
- GPA < 2.5
- Attendance < 75%
- Assignment Score < 70
- Current Grade < 70
- Students with 2+ risk factors are flagged as "at-risk"

## File Structure for Offline Use

```
student-performance-predictor/
├── app/
│   ├── app_simple.py      ← Offline application (use this!)
│   └── app.py             ← Full version (requires installation)
├── data/                  ← Student data files
├── results/               ← Analysis results
├── run_simple.bat         ← One-click launcher
└── README_OFFLINE.md      ← This file
```

## How to Use

### 1. Generate Sample Data
- Run the application
- Choose option 1 from the menu
- 30 sample students will be created in `data/sample_students_simple.csv`

### 2. Load Your Own Data
Create a CSV file with these columns:
```csv
Student_ID,Age,Gender,Socioeconomic_Status,Previous_GPA,Attendance_Rate,Assignment_Score,Current_Grade
S001,18,M,Medium,3.2,0.95,85,78
S002,19,F,Low,2.8,0.82,72,65
```

### 3. Analyze Students
- Load your data (option 2)
- Run analysis (option 3)
- View results (option 4)
- Save results (option 5)

## Example CSV Format
```csv
Student_ID,Age,Gender,Socioeconomic_Status,Previous_GPA,Attendance_Rate,Assignment_Score,Current_Grade
S001,18,M,Medium,3.2,0.95,85,78
S002,19,F,Low,2.8,0.82,72,65
S003,20,M,High,3.5,0.98,92,88
```

## Output Files

### Analysis Results (JSON)
```json
{
  "total_students": 30,
  "at_risk_count": 5,
  "risk_factors": {
    "Low GPA": 3,
    "Poor Attendance": 2,
    ...
  },
  "students": [...]
}
```

### At-Risk Students (CSV)
Exports a CSV file with all at-risk students for further action.

## For Advanced Users

If you want to install the full version with ML capabilities:

### 1. Install Python Dependencies
```bash
# Create virtual environment
python -m venv venv

# Activate it
venv\Scripts\activate

# Install packages (requires internet)
pip install pandas numpy scikit-learn matplotlib streamlit
```

### 2. Run Full Version
```bash
streamlit run app/app.py
```

## Troubleshooting

### "Python is not recognized"
- Install Python from https://python.org
- Make sure to check "Add Python to PATH" during installation

### CSV file not loading
- Check file encoding (use UTF-8)
- Ensure column names match exactly
- Remove special characters from data

### Want more features?
The offline version provides basic functionality. For advanced ML features:
1. Install the dependencies (requires internet)
2. Run the full version: `streamlit run app/app.py`

## Project Goals Met
- ✅ Problem: Early identification of at-risk students
- ✅ Userbase: Educators and administrators  
- ✅ Solution: Data-driven risk analysis
- ✅ Implementation: Working application
- ✅ Accessibility: Works offline, no installation needed

## License
This project is open source and can be used for educational purposes, portfolio projects, or real educational applications.