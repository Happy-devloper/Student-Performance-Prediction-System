#!/usr/bin/env python3
"""
Demo script for training and testing the student performance prediction model.
"""

import sys
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

def demo_data_creation():
    """Demonstrate data creation and exploration."""
    print("=== Data Creation Demo ===")
    
    from data.load_data import StudentDataLoader
    
    # Create data loader
    loader = StudentDataLoader()
    
    # Generate sample data
    print("Generating sample data...")
    df = loader.create_sample_data(500)
    
    # Display basic info
    print(f"\nDataset shape: {df.shape}")
    print(f"Columns: {list(df.columns)}")
    
    # Show at-risk distribution
    at_risk_percentage = df['At_Risk'].mean() * 100
    print(f"\nAt-risk students: {at_risk_percentage:.1f}%")
    
    # Show sample rows
    print("\nSample data (first 5 rows):")
    print(df[['Student_ID', 'Age', 'Previous_GPA', 'Attendance_Rate', 'Current_Grade', 'At_Risk']].head())
    
    # Save sample data
    data_path = Path('data')
    data_path.mkdir(exist_ok=True)
    
    loader.save_data(df, 'data/demo_students.csv')
    print(f"\nSample data saved to: data/demo_students.csv")
    
    return df

def demo_model_training():
    """Demonstrate model training and evaluation."""
    print("\n=== Model Training Demo ===")
    
    from data.load_data import StudentDataLoader
    from models.train import StudentPerformanceModel
    from sklearn.model_selection import train_test_split
    
    # Load or create data
    loader = StudentDataLoader()
    data_file = Path('data/demo_students.csv')
    
    if data_file.exists():
        print("Loading existing data...")
        df = loader.load_file(data_file)
    else:
        print("Creating new data...")
        df = loader.create_sample_data(500)
        loader.save_data(df, 'data/demo_students.csv')
    
    # Initialize model
    print("\nInitializing XGBoost model...")
    model = StudentPerformanceModel(model_type='xgboost')
    
    # Prepare features
    print("Preparing features...")
    X, y = model.prepare_features(df, target_col='At_Risk')
    print(f"Features: {X.shape[1]}, Samples: {len(y)}")
    
    # Split data
    print("Splitting data...")
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    print(f"Training set: {len(X_train)} samples")
    print(f"Test set: {len(X_test)} samples")
    
    # Train model
    print("\nTraining model...")
    train_metrics = model.train(X_train, y_train)
    
    print("\nTraining Metrics:")
    for metric, value in train_metrics.items():
        print(f"  {metric}: {value:.3f}")
    
    # Evaluate model
    print("\nEvaluating on test set...")
    test_metrics = model.evaluate(X_test, y_test)
    
    print("\nTest Metrics:")
    for metric, value in test_metrics.items():
        print(f"  {metric}: {value:.3f}")
    
    # Cross-validation
    print("\nPerforming cross-validation...")
    cv_results = model.cross_validate(X, y, cv_folds=5)
    
    print("\nCross-Validation Results:")
    for metric, value in cv_results.items():
        if 'mean' in metric:
            base_metric = metric.replace('cv_', '').replace('_mean', '')
            std_metric = f"cv_{base_metric}_std"
            std_value = cv_results.get(std_metric, 0)
            print(f"  {base_metric}: {value:.3f} (±{std_value:.3f})")
    
    # Make predictions
    print("\nMaking sample predictions...")
    sample_predictions, sample_probabilities = model.predict(X_test.head(5))
    
    print("\nSample predictions (first 5 test samples):")
    for i, (pred, prob) in enumerate(zip(sample_predictions, sample_probabilities)):
        actual = y_test.iloc[i]
        status = "AT RISK" if pred == 1 else "NOT AT RISK"
        confidence = prob[1] if pred == 1 else prob[0]
        correct = "✓" if pred == actual else "✗"
        print(f"  Sample {i+1}: {status} (confidence: {confidence:.3f}) - Actual: {actual} {correct}")
    
    # Save model
    models_path = Path('models')
    models_path.mkdir(exist_ok=True)
    
    model.save('models/demo_model.pkl')
    print(f"\nModel saved to: models/demo_model.pkl")
    
    return model, test_metrics

def demo_streamlit_app():
    """Provide instructions for running the Streamlit app."""
    print("\n=== Streamlit App Demo ===")
    
    app_path = Path('app/app.py')
    
    if app_path.exists():
        print("Streamlit app is available!")
        print("\nTo run the app:")
        print("1. Activate your virtual environment")
        print("2. Run: streamlit run app/app.py")
        print("3. Open http://localhost:8501 in your browser")
        
        print("\nApp features:")
        print("- Upload CSV/Excel files with student data")
        print("- View data preview and statistics")
        print("- Get AI-powered risk predictions")
        print("- See SHAP explanations for predictions")
        print("- Download results and reports")
    else:
        print("Streamlit app file not found.")

def create_visualizations():
    """Create simple visualizations for the demo."""
    print("\n=== Creating Visualizations ===")
    
    try:
        # Load data
        df = pd.read_csv('data/demo_students.csv')
        
        # Create output directory
        output_dir = Path('docs')
        output_dir.mkdir(exist_ok=True)
        
        # 1. At-risk distribution
        plt.figure(figsize=(10, 6))
        at_risk_counts = df['At_Risk'].value_counts()
        colors = ['lightgreen', 'lightcoral']
        
        plt.subplot(1, 2, 1)
        plt.bar(['Not At Risk', 'At Risk'], at_risk_counts.values, color=colors)
        plt.title('At-Risk Student Distribution')
        plt.ylabel('Count')
        
        plt.subplot(1, 2, 2)
        plt.pie(at_risk_counts.values, labels=['Not At Risk', 'At Risk'], 
                autopct='%1.1f%%', colors=colors)
        plt.title('At-Risk Proportion')
        
        plt.tight_layout()
        plt.savefig('docs/at_risk_distribution.png', dpi=150, bbox_inches='tight')
        print("Created: docs/at_risk_distribution.png")
        
        # 2. Feature distributions
        fig, axes = plt.subplots(2, 2, figsize=(12, 10))
        
        features = ['Previous_GPA', 'Attendance_Rate', 'Assignment_Score', 'Current_Grade']
        titles = ['Previous GPA', 'Attendance Rate', 'Assignment Score', 'Current Grade']
        
        for i, (feature, title) in enumerate(zip(features, titles)):
            ax = axes[i // 2, i % 2]
            ax.hist(df[feature], bins=20, edgecolor='black', alpha=0.7)
            ax.set_title(f'{title} Distribution')
            ax.set_xlabel(title)
            ax.set_ylabel('Count')
            ax.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig('docs/feature_distributions.png', dpi=150, bbox_inches='tight')
        print("Created: docs/feature_distributions.png")
        
        # 3. Correlation heatmap
        plt.figure(figsize=(10, 8))
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        correlation_matrix = df[numeric_cols].corr()
        
        import seaborn as sns
        sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', 
                   center=0, fmt='.2f', linewidths=1)
        plt.title('Feature Correlation Matrix')
        plt.tight_layout()
        plt.savefig('docs/correlation_matrix.png', dpi=150, bbox_inches='tight')
        print("Created: docs/correlation_matrix.png")
        
        plt.close('all')
        
    except Exception as e:
        print(f"Visualization creation failed: {e}")

def main():
    """Run the complete demo."""
    print("Education AI Student Performance Prediction System")
    print("Demo Script")
    print("=" * 70)
    
    # Create directories
    for dir_name in ['data', 'models', 'docs']:
        Path(dir_name).mkdir(exist_ok=True)
    
    # Run demos
    df = demo_data_creation()
    model, metrics = demo_model_training()
    create_visualizations()
    demo_streamlit_app()
    
    # Summary
    print("\n" + "=" * 70)
    print("DEMO COMPLETE!")
    print("\nCreated files:")
    print("- data/demo_students.csv: Sample dataset")
    print("- models/demo_model.pkl: Trained ML model")
    print("- docs/*.png: Visualization charts")
    
    print("\nKey metrics achieved:")
    print(f"- Accuracy: {metrics.get('accuracy', 0):.3f}")
    print(f"- Precision: {metrics.get('precision', 0):.3f}")
    print(f"- Recall: {metrics.get('recall', 0):.3f}")
    print(f"- F1 Score: {metrics.get('f1', 0):.3f}")
    
    print("\nNext steps:")
    print("1. Run the Streamlit app: streamlit run app/app.py")
    print("2. Explore the Jupyter notebook: notebooks/01_data_exploration.ipynb")
    print("3. Upload your own data to make predictions")
    
    print("\n" + "=" * 70)

if __name__ == "__main__":
    main()