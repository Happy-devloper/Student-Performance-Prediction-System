#!/usr/bin/env python3
"""
Simple offline version of the Education AI Student Performance Prediction System.
This version works without installing external dependencies.
"""

import sys
import os
import json
import csv
import random
import math
from datetime import datetime
from collections import Counter

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

class SimpleStudentAnalyzer:
    """Simple analyzer that works without ML libraries."""
    
    def __init__(self):
        self.students = []
        self.rules = [
            {"name": "Low GPA", "threshold": 2.5, "field": "Previous_GPA", "operator": "<"},
            {"name": "Poor Attendance", "threshold": 0.75, "field": "Attendance_Rate", "operator": "<"},
            {"name": "Low Assignment Score", "threshold": 70, "field": "Assignment_Score", "operator": "<"},
            {"name": "Low Current Grade", "threshold": 70, "field": "Current_Grade", "operator": "<"}
        ]
    
    def load_csv(self, filepath):
        """Load CSV file without pandas."""
        students = []
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    # Convert numeric fields
                    for key in row:
                        if key in ['Age', 'Previous_GPA', 'Attendance_Rate', 
                                  'Assignment_Score', 'Current_Grade']:
                            try:
                                row[key] = float(row[key])
                            except:
                                row[key] = 0.0
                    students.append(row)
            self.students = students
            return True, f"Loaded {len(students)} students"
        except Exception as e:
            return False, f"Error loading file: {str(e)}"
    
    def analyze_students(self):
        """Analyze students using simple rules."""
        if not self.students:
            return {"error": "No data loaded"}
        
        results = {
            "total_students": len(self.students),
            "at_risk_count": 0,
            "risk_factors": {},
            "students": []
        }
        
        for student in self.students:
            student_risks = []
            risk_score = 0
            
            # Apply rules
            for rule in self.rules:
                field = rule["field"]
                threshold = rule["threshold"]
                operator = rule["operator"]
                
                if field in student:
                    value = student[field]
                    
                    if operator == "<" and value < threshold:
                        student_risks.append(rule["name"])
                        risk_score += 1
                    elif operator == ">" and value > threshold:
                        student_risks.append(rule["name"])
                        risk_score += 1
            
            # Determine if at-risk
            is_at_risk = risk_score >= 2  # At least 2 risk factors
            
            student_result = {
                "id": student.get('Student_ID', 'Unknown'),
                "age": student.get('Age', 0),
                "gpa": student.get('Previous_GPA', 0),
                "attendance": student.get('Attendance_Rate', 0),
                "assignment_score": student.get('Assignment_Score', 0),
                "current_grade": student.get('Current_Grade', 0),
                "risk_factors": student_risks,
                "risk_score": risk_score,
                "is_at_risk": is_at_risk
            }
            
            results["students"].append(student_result)
            
            if is_at_risk:
                results["at_risk_count"] += 1
            
            # Track risk factors
            for risk in student_risks:
                results["risk_factors"][risk] = results["risk_factors"].get(risk, 0) + 1
        
        return results
    
    def generate_sample_data(self, num_students=50):
        """Generate sample student data."""
        students = []
        
        for i in range(num_students):
            student = {
                "Student_ID": f"S{str(i+1).zfill(3)}",
                "Age": random.randint(17, 25),
                "Gender": random.choice(["M", "F"]),
                "Socioeconomic_Status": random.choice(["Low", "Medium", "High"]),
                "Previous_GPA": round(random.uniform(2.0, 4.0), 2),
                "Attendance_Rate": round(random.uniform(0.7, 1.0), 2),
                "Assignment_Score": random.randint(60, 100),
                "Current_Grade": random.randint(50, 100)
            }
            students.append(student)
        
        # Save to file
        output_file = "data/sample_students_simple.csv"
        os.makedirs("data", exist_ok=True)
        
        with open(output_file, 'w', newline='', encoding='utf-8') as f:
            fieldnames = students[0].keys()
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(students)
        
        self.students = students
        return output_file

def main():
    """Main function for the simple analyzer."""
    print("=" * 70)
    print("EDUCATION AI STUDENT PERFORMANCE PREDICTION SYSTEM")
    print("Simple Offline Version")
    print("=" * 70)
    
    analyzer = SimpleStudentAnalyzer()
    
    while True:
        print("\n" + "=" * 50)
        print("MAIN MENU")
        print("=" * 50)
        print("1. Generate Sample Data")
        print("2. Load CSV File")
        print("3. Analyze Students")
        print("4. View Analysis Results")
        print("5. Save Results to File")
        print("6. Exit")
        print("-" * 50)
        
        choice = input("Enter your choice (1-6): ").strip()
        
        if choice == "1":
            print("\nGenerating sample data...")
            output_file = analyzer.generate_sample_data(30)
            print(f"✓ Sample data generated: {output_file}")
            print(f"✓ {len(analyzer.students)} students created")
            
        elif choice == "2":
            print("\nLoad CSV File")
            print("Expected columns: Student_ID, Age, Gender, Socioeconomic_Status,")
            print("Previous_GPA, Attendance_Rate, Assignment_Score, Current_Grade")
            print("-" * 50)
            
            filepath = input("Enter CSV file path (or press Enter for sample): ").strip()
            
            if not filepath:
                filepath = "data/sample_students_simple.csv"
                if not os.path.exists(filepath):
                    print("Sample file not found. Generating sample data first...")
                    analyzer.generate_sample_data(30)
            
            success, message = analyzer.load_csv(filepath)
            if success:
                print(f"✓ {message}")
            else:
                print(f"✗ {message}")
        
        elif choice == "3":
            if not analyzer.students:
                print("✗ No data loaded. Please load or generate data first.")
                continue
            
            print("\nAnalyzing students...")
            results = analyzer.analyze_students()
            
            print(f"✓ Analysis complete!")
            print(f"  Total students: {results['total_students']}")
            print(f"  At-risk students: {results['at_risk_count']}")
            
            if results['at_risk_count'] > 0:
                at_risk_percentage = (results['at_risk_count'] / results['total_students']) * 100
                print(f"  At-risk percentage: {at_risk_percentage:.1f}%")
            
            analyzer.last_results = results
        
        elif choice == "4":
            if not hasattr(analyzer, 'last_results'):
                print("✗ No analysis results available. Please run analysis first.")
                continue
            
            results = analyzer.last_results
            
            print("\n" + "=" * 50)
            print("ANALYSIS RESULTS")
            print("=" * 50)
            print(f"Total Students: {results['total_students']}")
            print(f"At-Risk Students: {results['at_risk_count']}")
            
            if results['at_risk_count'] > 0:
                at_risk_percentage = (results['at_risk_count'] / results['total_students']) * 100
                print(f"At-Risk Percentage: {at_risk_percentage:.1f}%")
            
            print("\nRisk Factors Distribution:")
            for risk, count in results['risk_factors'].items():
                percentage = (count / results['total_students']) * 100
                print(f"  {risk}: {count} students ({percentage:.1f}%)")
            
            print("\n" + "-" * 50)
            print("AT-RISK STUDENTS DETAILS:")
            print("-" * 50)
            
            at_risk_students = [s for s in results['students'] if s['is_at_risk']]
            
            if at_risk_students:
                for i, student in enumerate(at_risk_students[:10], 1):  # Show first 10
                    print(f"\n{i}. Student ID: {student['id']}")
                    print(f"   Age: {student['age']}, GPA: {student['gpa']:.2f}")
                    print(f"   Attendance: {student['attendance']:.2f}, Grade: {student['current_grade']}")
                    print(f"   Risk Score: {student['risk_score']}/4")
                    print(f"   Risk Factors: {', '.join(student['risk_factors'])}")
                
                if len(at_risk_students) > 10:
                    print(f"\n... and {len(at_risk_students) - 10} more at-risk students")
            else:
                print("No at-risk students found.")
        
        elif choice == "5":
            if not hasattr(analyzer, 'last_results'):
                print("✗ No analysis results to save.")
                continue
            
            results = analyzer.last_results
            
            # Save to JSON
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            json_file = f"results/analysis_{timestamp}.json"
            csv_file = f"results/at_risk_students_{timestamp}.csv"
            
            os.makedirs("results", exist_ok=True)
            
            # Save JSON
            with open(json_file, 'w', encoding='utf-8') as f:
                json.dump(results, f, indent=2)
            
            # Save CSV with at-risk students
            at_risk_students = [s for s in results['students'] if s['is_at_risk']]
            if at_risk_students:
                with open(csv_file, 'w', newline='', encoding='utf-8') as f:
                    fieldnames = at_risk_students[0].keys()
                    writer = csv.DictWriter(f, fieldnames=fieldnames)
                    writer.writeheader()
                    writer.writerows(at_risk_students)
            
            print(f"\n✓ Results saved:")
            print(f"  JSON report: {json_file}")
            if at_risk_students:
                print(f"  CSV at-risk list: {csv_file}")
                print(f"  {len(at_risk_students)} at-risk students exported")
        
        elif choice == "6":
            print("\nThank you for using the Education AI Student Performance Prediction System!")
            print("Goodbye!")
            break
        
        else:
            print("✗ Invalid choice. Please enter a number between 1 and 6.")

if __name__ == "__main__":
    # Create necessary directories
    for dir_name in ["data", "results", "models"]:
        os.makedirs(dir_name, exist_ok=True)
    
    main()