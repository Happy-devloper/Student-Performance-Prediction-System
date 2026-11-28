#!/usr/bin/env python3
"""
Minimal test without any external dependencies.
"""

import sys
import os

print("Minimal Project Test")
print("=" * 50)

# Check basic Python environment
print(f"Python version: {sys.version}")
print(f"Current directory: {os.getcwd()}")

# Check if we can create directories
try:
    os.makedirs("test_data", exist_ok=True)
    print("[OK] Can create directories")
except:
    print("[FAIL] Cannot create directories")

# Check if we can write files
try:
    with open("test_data/test.txt", "w") as f:
        f.write("Test")
    print("[OK] Can write files")
except:
    print("[FAIL] Cannot write files")

# Try to import basic modules
modules_to_test = ["pandas", "numpy", "sklearn", "streamlit"]
for module in modules_to_test:
    try:
        __import__(module)
        print(f"[OK] {module} is available")
    except ImportError:
        print(f"[INFO] {module} is not installed (will be installed during setup)")

# Test project structure
print("\nChecking project structure...")
required_dirs = ["app", "src", "src/data", "src/models", "notebooks"]
for dir_path in required_dirs:
    if os.path.exists(dir_path):
        print(f"[OK] {dir_path}/ exists")
    else:
        print(f"[MISSING] {dir_path}/")

required_files = [
    "app/app.py",
    "src/data/load_data.py", 
    "src/models/train.py",
    "requirements_simple.txt",
    "README.md"
]

for file_path in required_files:
    if os.path.exists(file_path):
        print(f"[OK] {file_path} exists")
    else:
        print(f"[MISSING] {file_path}")

print("\n" + "=" * 50)
print("Test complete!")
print("\nTo set up the project:")
print("1. Run: .\\setup.ps1  (or .\\setup.bat)")
print("2. Activate venv: .\\venv\\Scripts\\Activate.ps1")
print("3. Run app: streamlit run app/app.py")