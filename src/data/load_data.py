"""Data loading and preprocessing utilities."""

import pandas as pd
import numpy as np
import logging
from pathlib import Path
from typing import Union, Tuple, Optional

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class StudentDataLoader:
    """Load and validate student data from various sources."""
    
    def __init__(self, data_dir: Union[str, Path] = None):
        """
        Initialize the data loader.
        
        Parameters
        ----------
        data_dir : str or Path, optional
            Directory containing data files
        """
        self.data_dir = Path(data_dir) if data_dir else Path.cwd() / 'data'
        self.data_dir.mkdir(parents=True, exist_ok=True)
        
        # Expected columns for student data
        self.expected_columns = {
            'required': ['Student_ID'],
            'demographic': ['Age', 'Gender', 'Socioeconomic_Status'],
            'academic': ['Previous_GPA', 'Current_Grade'],
            'behavioral': ['Attendance_Rate', 'Assignment_Score']
        }
    
    def load_csv(self, filepath: Union[str, Path]) -> pd.DataFrame:
        """
        Load data from CSV file.
        
        Parameters
        ----------
        filepath : str or Path
            Path to CSV file
            
        Returns
        -------
        pd.DataFrame
            Loaded data
        """
        try:
            df = pd.read_csv(filepath)
            logger.info(f"Loaded {len(df)} rows from {filepath}")
            return df
        except Exception as e:
            logger.error(f"Error loading CSV from {filepath}: {e}")
            raise
    
    def load_excel(self, filepath: Union[str, Path]) -> pd.DataFrame:
        """
        Load data from Excel file.
        
        Parameters
        ----------
        filepath : str or Path
            Path to Excel file
            
        Returns
        -------
        pd.DataFrame
            Loaded data
        """
        try:
            df = pd.read_excel(filepath)
            logger.info(f"Loaded {len(df)} rows from {filepath}")
            return df
        except Exception as e:
            logger.error(f"Error loading Excel from {filepath}: {e}")
            raise
    
    def load_file(self, filepath: Union[str, Path]) -> pd.DataFrame:
        """
        Load data from file (auto-detect format).
        
        Parameters
        ----------
        filepath : str or Path
            Path to data file
            
        Returns
        -------
        pd.DataFrame
            Loaded data
        """
        filepath = Path(filepath)
        if not filepath.exists():
            raise FileNotFoundError(f"File not found: {filepath}")
        
        if filepath.suffix.lower() == '.csv':
            return self.load_csv(filepath)
        elif filepath.suffix.lower() in ['.xlsx', '.xls']:
            return self.load_excel(filepath)
        else:
            raise ValueError(f"Unsupported file format: {filepath.suffix}")
    
    def validate_data(self, df: pd.DataFrame) -> Tuple[bool, str]:
        """
        Validate student data structure.
        
        Parameters
        ----------
        df : pd.DataFrame
            Data to validate
            
        Returns
        -------
        tuple
            (is_valid, message)
        """
        # Check required columns
        missing_required = []
        for col in self.expected_columns['required']:
            if col not in df.columns:
                missing_required.append(col)
        
        if missing_required:
            return False, f"Missing required columns: {missing_required}"
        
        # Check for at least some expected columns
        found_columns = []
        for category in ['demographic', 'academic', 'behavioral']:
            for col in self.expected_columns[category]:
                if col in df.columns:
                    found_columns.append(col)
        
        if len(found_columns) < 3:  # At least 3 expected columns
            return False, f"Insufficient data columns. Found: {found_columns}"
        
        # Check data types
        numeric_columns = ['Age', 'Previous_GPA', 'Attendance_Rate', 'Assignment_Score', 'Current_Grade']
        for col in numeric_columns:
            if col in df.columns:
                try:
                    df[col] = pd.to_numeric(df[col], errors='coerce')
                except:
                    return False, f"Column {col} contains non-numeric values"
        
        return True, f"Data validated. Found columns: {list(df.columns)}"
    
    def create_sample_data(self, n_samples: int = 100) -> pd.DataFrame:
        """
        Create synthetic sample data for testing.
        
        Parameters
        ----------
        n_samples : int
            Number of samples to create
            
        Returns
        -------
        pd.DataFrame
            Synthetic student data
        """
        np.random.seed(42)
        
        # Generate synthetic data
        data = {
            'Student_ID': [f'S{str(i).zfill(3)}' for i in range(1, n_samples + 1)],
            'Age': np.random.randint(17, 25, n_samples),
            'Gender': np.random.choice(['M', 'F'], n_samples, p=[0.5, 0.5]),
            'Socioeconomic_Status': np.random.choice(['Low', 'Medium', 'High'], n_samples, p=[0.3, 0.5, 0.2]),
            'Previous_GPA': np.round(np.random.uniform(2.0, 4.0, n_samples), 2),
            'Attendance_Rate': np.round(np.random.uniform(0.7, 1.0, n_samples), 2),
            'Assignment_Score': np.random.randint(60, 100, n_samples),
            'Current_Grade': np.random.randint(50, 100, n_samples)
        }
        
        # Create at-risk flag (simplified logic for demo)
        df = pd.DataFrame(data)
        df['At_Risk'] = ((df['Current_Grade'] < 70) | 
                         (df['Attendance_Rate'] < 0.8) | 
                         (df['Assignment_Score'] < 70)).astype(int)
        
        logger.info(f"Created synthetic data with {n_samples} samples")
        return df
    
    def save_data(self, df: pd.DataFrame, filename: str) -> Path:
        """
        Save data to file.
        
        Parameters
        ----------
        df : pd.DataFrame
            Data to save
        filename : str
            Output filename
            
        Returns
        -------
        Path
            Path to saved file
        """
        filepath = self.data_dir / filename
        
        if filename.endswith('.csv'):
            df.to_csv(filepath, index=False)
        elif filename.endswith(('.xlsx', '.xls')):
            df.to_excel(filepath, index=False)
        else:
            filepath = filepath.with_suffix('.csv')
            df.to_csv(filepath, index=False)
        
        logger.info(f"Saved data to {filepath}")
        return filepath


def test_loader():
    """Test the data loader functionality."""
    loader = StudentDataLoader()
    
    # Create sample data
    sample_df = loader.create_sample_data(50)
    
    # Validate the sample data
    is_valid, message = loader.validate_data(sample_df)
    print(f"Validation: {is_valid}")
    print(f"Message: {message}")
    
    # Save sample data
    saved_path = loader.save_data(sample_df, 'sample_student_data.csv')
    print(f"Saved to: {saved_path}")
    
    # Load it back
    loaded_df = loader.load_file(saved_path)
    print(f"Loaded {len(loaded_df)} rows")
    
    return sample_df


if __name__ == "__main__":
    df = test_loader()
    print("\nSample data preview:")
    print(df.head())