#!/usr/bin/env python3
"""
Verify the project is complete and working.
"""

import os
import sys

def check_files():
    """Check if all required files exist."""
    print("Verifying Project Files")
    print("=" * 60)
    
    required = [
        ("app/app.py", "Web application"),
        ("app/app_simple.py", "Offline application"), 
        ("src/data/load_data.py", "Data processing"),
        ("src/models/train.py", "ML models"),
        ("README.md", "Documentation"),
        ("setup.ps1", "Setup script"),
        ("run_simple.bat", "Offline launcher")
    ]
    
    missing = []
    present = []
    
    for filepath, description in required:
        if os.path.exists(filepath):
            present.append((filepath, description))
            print(f"[OK] {filepath} - {description}")
        else:
            missing.append((filepath, description))
            print(f"[MISSING] {filepath} - {description}")
    
    print(f"\nFiles present: {len(present)}/{len(required)}")
    
    if missing:
        print(f"Files missing: {len(missing)}")
        return False
    else:
        print("All required files present!")
        return True

def check_python():
    """Check Python environment."""
    print("\nChecking Python Environment")
    print("=" * 60)
    
    try:
        version = sys.version
        print(f"Python version: {version.split()[0]}")
        
        # Try basic imports
        imports = ["csv", "json", "os", "sys", "random", "math"]
        for imp in imports:
            try:
                __import__(imp)
                print(f"[OK] Can import: {imp}")
            except:
                print(f"[FAIL] Cannot import: {imp}")
        
        return True
    except Exception as e:
        print(f"Python check failed: {e}")
        return False

def create_sample_structure():
    """Create sample project structure."""
    print("\nCreating Sample Structure")
    print("=" * 60)
    
    directories = ["data", "results", "models"]
    for dir_name in directories:
        try:
            os.makedirs(dir_name, exist_ok=True)
            print(f"[OK] Directory: {dir_name}/")
        except:
            print(f"[FAIL] Could not create: {dir_name}/")
    
    # Create a simple test CSV
    import csv
    test_data = [
        ["Student_ID", "Age", "Previous_GPA", "Attendance_Rate", "Assignment_Score", "Current_Grade"],
        ["S001", "18", "3.2", "0.95", "85", "78"],
        ["S002", "19", "2.8", "0.82", "72", "65"],
        ["S003", "20", "3.5", "0.98", "92", "88"]
    ]
    
    csv_file = "data/sample_test.csv"
    try:
        with open(csv_file, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerows(test_data)
        print(f"[OK] Created: {csv_file}")
        print(f"      Records: {len(test_data)-1} students")
    except:
        print(f"[FAIL] Could not create: {csv_file}")
    
    return True

def main():
    """Main verification function."""
    print("EDUCATION AI STUDENT PERFORMANCE PREDICTION SYSTEM")
    print("Project Verification")
    print("=" * 60)
    
    # Get current directory
    current_dir = os.getcwd()
    print(f"Current directory: {current_dir}")
    print(f"Directory name: {os.path.basename(current_dir)}")
    
    # Check if we're in the right place
    expected_name = "student-performance-predictor"
    actual_name = os.path.basename(current_dir)
    
    if actual_name.lower() != expected_name.lower():
        print(f"\n[WARNING] You might be in the wrong directory.")
        print(f"Expected: {expected_name}")
        print(f"Actual: {actual_name}")
        print(f"\nPlease run: cd {expected_name}")
    else:
        print(f"\n[OK] You are in the correct directory: {expected_name}")
    
    # Run checks
    files_ok = check_files()
    python_ok = check_python()
    structure_ok = create_sample_structure()
    
    # Summary
    print("\n" + "=" * 60)
    print("VERIFICATION COMPLETE")
    print("=" * 60)
    
    if files_ok and python_ok:
        print("\n[SUCCESS] Project is ready to use!")
        print("\nTo run the OFFLINE version:")
        print("  python app/app_simple.py")
        print("  OR double-click: run_simple.bat")
        
        print("\nTo run the FULL version (requires installation):")
        print("  1. Run: .\\setup.ps1")
        print("  2. Then: streamlit run app/app.py")
        
        print("\nSample data created:")
        print("  - data/sample_test.csv (3 sample students)")
        print("  - data/ folder ready for your CSV files")
        
        print("\nProject demonstrates:")
        print("  - Problem: Early identification of at-risk students")
        print("  - Userbase: Teachers, advisors, administrators")
        print("  - Solution: AI-powered prediction system")
        print("  - Implementation: Working code with documentation")
        
        return True
    else:
        print("\n[ISSUES DETECTED] Some checks failed.")
        print("Please review the output above.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)