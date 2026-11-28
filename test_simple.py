#!/usr/bin/env python3
"""
Automated test of the simple offline version.
"""

import sys
import os

# Add the simple app to path
sys.path.append(os.path.dirname(__file__))

def test_simple_analyzer():
    """Test the simple analyzer functionality."""
    print("Testing Simple Student Performance Analyzer")
    print("=" * 60)
    
    # Import the SimpleStudentAnalyzer class
    from app.app_simple import SimpleStudentAnalyzer
    
    # Create analyzer
    analyzer = SimpleStudentAnalyzer()
    
    # Test 1: Generate sample data
    print("\n1. Generating sample data...")
    output_file = analyzer.generate_sample_data(10)
    print(f"   ✓ Created: {output_file}")
    print(f"   ✓ Students: {len(analyzer.students)}")
    
    # Test 2: Analyze students
    print("\n2. Analyzing students...")
    results = analyzer.analyze_students()
    
    print(f"   ✓ Total students: {results['total_students']}")
    print(f"   ✓ At-risk students: {results['at_risk_count']}")
    
    if results['at_risk_count'] > 0:
        percentage = (results['at_risk_count'] / results['total_students']) * 100
        print(f"   ✓ At-risk percentage: {percentage:.1f}%")
    
    # Test 3: Show risk factors
    print("\n3. Risk factors found:")
    for risk, count in results['risk_factors'].items():
        percentage = (count / results['total_students']) * 100
        print(f"   - {risk}: {count} students ({percentage:.1f}%)")
    
    # Test 4: Show at-risk students
    print("\n4. At-risk students (first 3):")
    at_risk = [s for s in results['students'] if s['is_at_risk']]
    
    if at_risk:
        for i, student in enumerate(at_risk[:3], 1):
            print(f"   {i}. ID: {student['id']}")
            print(f"      Risk score: {student['risk_score']}/4")
            print(f"      Factors: {', '.join(student['risk_factors'])}")
    else:
        print("   No at-risk students in this sample.")
    
    # Test 5: Create directories
    print("\n5. Creating project directories...")
    for dir_name in ["data", "results", "models"]:
        os.makedirs(dir_name, exist_ok=True)
        print(f"   ✓ Created: {dir_name}/")
    
    return True

def create_sample_csv():
    """Create a sample CSV file for testing."""
    print("\n" + "=" * 60)
    print("Creating Sample CSV File")
    print("=" * 60)
    
    import csv
    import random
    
    # Sample data
    students = []
    for i in range(20):
        student = {
            "Student_ID": f"TEST{str(i+1).zfill(3)}",
            "Age": random.randint(17, 22),
            "Gender": random.choice(["M", "F"]),
            "Socioeconomic_Status": random.choice(["Low", "Medium", "High"]),
            "Previous_GPA": round(random.uniform(1.5, 4.0), 2),
            "Attendance_Rate": round(random.uniform(0.6, 1.0), 2),
            "Assignment_Score": random.randint(50, 100),
            "Current_Grade": random.randint(40, 100)
        }
        students.append(student)
    
    # Save to file
    filename = "data/test_students.csv"
    os.makedirs("data", exist_ok=True)
    
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        fieldnames = students[0].keys()
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(students)
    
    print(f"✓ Created: {filename}")
    print(f"✓ Records: {len(students)}")
    
    # Show sample of data
    print("\nSample data (first 3 records):")
    for i in range(3):
        print(f"  {students[i]['Student_ID']}: GPA={students[i]['Previous_GPA']}, "
              f"Attendance={students[i]['Attendance_Rate']}, "
              f"Grade={students[i]['Current_Grade']}")
    
    return filename

def test_csv_loading():
    """Test CSV loading functionality."""
    print("\n" + "=" * 60)
    print("Testing CSV Loading")
    print("=" * 60)
    
    from app.app_simple import SimpleStudentAnalyzer
    
    analyzer = SimpleStudentAnalyzer()
    
    # First create a test file if it doesn't exist
    test_file = "data/test_students.csv"
    if not os.path.exists(test_file):
        create_sample_csv()
    
    # Load the CSV
    print(f"\nLoading: {test_file}")
    success, message = analyzer.load_csv(test_file)
    
    if success:
        print(f"✓ {message}")
        
        # Analyze
        results = analyzer.analyze_students()
        print(f"✓ Analysis complete")
        print(f"  Total: {results['total_students']}")
        print(f"  At-risk: {results['at_risk_count']}")
        
        if results['at_risk_count'] > 0:
            percentage = (results['at_risk_count'] / results['total_students']) * 100
            print(f"  Percentage: {percentage:.1f}%")
    else:
        print(f"✗ {message}")
    
    return success

def main():
    """Run all tests."""
    print("EDUCATION AI STUDENT PERFORMANCE PREDICTION SYSTEM")
    print("Automated Test Suite")
    print("=" * 60)
    
    tests_passed = 0
    total_tests = 3
    
    try:
        # Test 1: Basic analyzer
        if test_simple_analyzer():
            tests_passed += 1
        
        # Test 2: CSV creation
        create_sample_csv()
        tests_passed += 1
        
        # Test 3: CSV loading
        if test_csv_loading():
            tests_passed += 1
        
    except Exception as e:
        print(f"\nError during testing: {e}")
        import traceback
        traceback.print_exc()
    
    # Summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    print(f"Tests passed: {tests_passed}/{total_tests}")
    
    if tests_passed == total_tests:
        print("✓ All tests passed! The offline system is working.")
    else:
        print("⚠ Some tests failed. Review the output above.")
    
    print("\n" + "=" * 60)
    print("READY TO USE!")
    print("=" * 60)
    print("\nTo use the interactive version:")
    print("1. Open Command Prompt or PowerShell")
    print("2. Navigate to this folder")
    print("3. Run: python app/app_simple.py")
    print("\nOr use the batch file:")
    print("   Double-click: run_simple.bat")
    print("\nFiles created:")
    print("- data/sample_students_simple.csv")
    print("- data/test_students.csv")
    print("- results/ (empty, will hold analysis results)")
    
    return tests_passed == total_tests

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)