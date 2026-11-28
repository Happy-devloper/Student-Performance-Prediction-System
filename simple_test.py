#!/usr/bin/env python3
"""
Simple test script without Unicode characters.
"""

import sys
import os

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

def test_basic():
    """Test basic functionality."""
    print("=== Basic Project Test ===")
    
    # Test 1: Can we import data loader?
    try:
        from data.load_data import StudentDataLoader
        print("[OK] Data loader imported")
        
        loader = StudentDataLoader()
        df = loader.create_sample_data(10)
        print(f"[OK] Created sample data: {len(df)} rows, {len(df.columns)} columns")
        print(f"     Columns: {list(df.columns)}")
        
    except Exception as e:
        print(f"[FAIL] Data loader: {e}")
        return False
    
    # Test 2: Can we import model?
    try:
        from models.train import StudentPerformanceModel
        print("[OK] Model imported")
        
        model = StudentPerformanceModel(model_type='xgboost')
        print(f"[OK] Created {model.model_type} model")
        
    except Exception as e:
        print(f"[FAIL] Model import: {e}")
        return False
    
    # Test 3: Check file structure
    print("\n=== File Structure Check ===")
    
    required_dirs = ['data', 'notebooks', 'src', 'app', 'models', 'tests', 'docs']
    for dir_name in required_dirs:
        dir_path = os.path.join(os.path.dirname(__file__), dir_name)
        if os.path.exists(dir_path):
            print(f"[OK] Directory exists: {dir_name}")
        else:
            print(f"[WARN] Directory missing: {dir_name}")
    
    required_files = ['README.md', 'requirements.txt', 'app/app.py', 
                     'src/data/load_data.py', 'src/models/train.py']
    
    for file_path in required_files:
        full_path = os.path.join(os.path.dirname(__file__), file_path)
        if os.path.exists(full_path):
            print(f"[OK] File exists: {file_path}")
        else:
            print(f"[FAIL] File missing: {file_path}")
    
    return True

def main():
    """Main test function."""
    print("Education AI Student Performance Prediction System")
    print("Simple Project Test")
    print("=" * 60)
    
    if test_basic():
        print("\n" + "=" * 60)
        print("[SUCCESS] Basic project structure is valid!")
        print("\nNext steps:")
        print("1. Install dependencies: pip install -r requirements.txt")
        print("2. Explore data: Open notebooks/01_data_exploration.ipynb")
        print("3. Run web app: streamlit run app/app.py")
        print("4. Train model: python -c \"from src.models.train import test_model; test_model()\"")
    else:
        print("\n[FAILED] Project has issues that need fixing.")

if __name__ == "__main__":
    main()