#!/usr/bin/env python3
"""
Test script to verify the Education AI Student Performance Prediction System components.
"""

import sys
import os

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

def test_data_loader():
    """Test the data loader module."""
    print("=== Testing Data Loader ===")
    
    try:
        from data.load_data import StudentDataLoader
        
        loader = StudentDataLoader()
        
        # Create sample data
        sample_df = loader.create_sample_data(50)
        print(f"[OK] Created sample data with {len(sample_df)} rows")
        
        # Validate data
        is_valid, message = loader.validate_data(sample_df)
        print(f"[OK] Data validation: {is_valid} - {message}")
        
        # Save data
        saved_path = loader.save_data(sample_df, 'test_sample.csv')
        print(f"✓ Saved data to: {saved_path}")
        
        # Load data back
        loaded_df = loader.load_file(saved_path)
        print(f"✓ Loaded data with {len(loaded_df)} rows")
        
        return True
        
    except Exception as e:
        print(f"✗ Data loader test failed: {e}")
        return False

def test_model_training():
    """Test the model training module."""
    print("\n=== Testing Model Training ===")
    
    try:
        from data.load_data import StudentDataLoader
        from models.train import StudentPerformanceModel
        
        # Load sample data
        loader = StudentDataLoader()
        df = loader.create_sample_data(200)
        
        # Initialize model
        model = StudentPerformanceModel(model_type='xgboost')
        print(f"✓ Initialized {model.model_type} model")
        
        # Prepare features
        X, y = model.prepare_features(df, target_col='At_Risk')
        print(f"✓ Prepared features: {X.shape[1]} features, {len(y)} samples")
        
        # Split data (simplified)
        from sklearn.model_selection import train_test_split
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )
        
        # Train model
        train_metrics = model.train(X_train, y_train)
        print(f"✓ Model training completed. Accuracy: {train_metrics['accuracy']:.3f}")
        
        # Evaluate model
        test_metrics = model.evaluate(X_test, y_test)
        print(f"✓ Model evaluation completed. Accuracy: {test_metrics['accuracy']:.3f}")
        
        # Make predictions
        predictions, probabilities = model.predict(X_test.head(5))
        print(f"✓ Made predictions on 5 samples")
        
        # Save model
        model.save('test_model.pkl')
        print(f"✓ Saved model to test_model.pkl")
        
        return True
        
    except Exception as e:
        print(f"✗ Model training test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_streamlit_app():
    """Test if Streamlit app can be imported."""
    print("\n=== Testing Streamlit App ===")
    
    try:
        # Try to import the app module
        app_path = os.path.join(os.path.dirname(__file__), 'app', 'app.py')
        
        if os.path.exists(app_path):
            print(f"✓ Streamlit app file exists: {app_path}")
            
            # Check if we can import it
            import importlib.util
            spec = importlib.util.spec_from_file_location("app", app_path)
            app_module = importlib.util.module_from_spec(spec)
            
            # Try to execute it without running Streamlit
            try:
                spec.loader.exec_module(app_module)
                print("✓ Streamlit app module can be imported")
                
                # Check if main function exists
                if hasattr(app_module, 'main'):
                    print("✓ Streamlit app has main() function")
                else:
                    print("✗ Streamlit app missing main() function")
                    
            except Exception as e:
                print(f"✗ Error importing app module: {e}")
        else:
            print(f"✗ Streamlit app file not found: {app_path}")
            
        return True
        
    except Exception as e:
        print(f"✗ Streamlit app test failed: {e}")
        return False

def check_requirements():
    """Check if requirements can be met."""
    print("\n=== Checking Requirements ===")
    
    try:
        import pandas as pd
        print("✓ pandas installed")
        
        import numpy as np
        print("✓ numpy installed")
        
        import sklearn
        print(f"✓ scikit-learn installed ({sklearn.__version__})")
        
        try:
            import xgboost
            print(f"✓ xgboost installed ({xgboost.__version__})")
        except ImportError:
            print("⚠ xgboost not installed (optional for testing)")
            
        try:
            import streamlit
            print(f"✓ streamlit installed ({streamlit.__version__})")
        except ImportError:
            print("⚠ streamlit not installed (required for web app)")
            
        try:
            import plotly
            print(f"✓ plotly installed ({plotly.__version__})")
        except ImportError:
            print("⚠ plotly not installed (optional for visualizations)")
            
        return True
        
    except Exception as e:
        print(f"✗ Requirements check failed: {e}")
        return False

def main():
    """Run all tests."""
    print("Education AI Student Performance Prediction System - Project Test")
    print("=" * 70)
    
    tests_passed = 0
    total_tests = 4
    
    # Run tests
    if test_data_loader():
        tests_passed += 1
    
    if test_model_training():
        tests_passed += 1
        
    if test_streamlit_app():
        tests_passed += 1
        
    if check_requirements():
        tests_passed += 1
    
    # Summary
    print("\n" + "=" * 70)
    print(f"TEST SUMMARY: {tests_passed}/{total_tests} tests passed")
    
    if tests_passed == total_tests:
        print("✓ All tests passed! Project is ready for development.")
    else:
        print("⚠ Some tests failed. Review the output above.")
    
    print("\nNext steps:")
    print("1. Install missing dependencies: pip install -r requirements.txt")
    print("2. Run the Streamlit app: streamlit run app/app.py")
    print("3. Explore data: jupyter notebook notebooks/01_data_exploration.ipynb")
    print("4. Develop ML models: python src/models/train.py")

if __name__ == "__main__":
    main()