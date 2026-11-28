# Education AI Student Performance Prediction System

## Project Overview
An AI-powered system that predicts student academic performance based on demographic, behavioral, and academic features to identify at-risk students early. The system enables educators to provide targeted interventions and improve student outcomes through data-driven insights.

## Features
- CSV/Excel data import for student information
- ML-based risk prediction (at-risk vs not-at-risk)
- SHAP explanations for model interpretability
- Intervention recommendations based on risk factors
- Progress monitoring and alert system
- Streamlit web interface for easy use
- Ethical AI with fairness testing and privacy protection

## Quick Start

### Prerequisites
- Python 3.9+
- pip package manager
- Git (optional)

### Installation

#### Option 1: Using Setup Script (Windows)
```bash
# Run the PowerShell setup script
.\setup.ps1

# Or the batch script
.\setup.bat
```

#### Option 2: Manual Setup
```bash
# Clone the repository
git clone <repository-url>
cd student-performance-predictor

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create directories
mkdir -p data models notebooks

# Generate sample data
python -c "import sys; sys.path.append('src'); from data.load_data import StudentDataLoader; loader = StudentDataLoader(); df = loader.create_sample_data(100); loader.save_data(df, 'data/sample_students.csv')"
```

#### Option 3: Using Docker
```bash
# Build and run with Docker Compose
docker-compose up --build

# Or build individually
docker build -t student-predictor .
docker run -p 8501:8501 student-predictor
```

### Running the Application
```bash
# Activate virtual environment first
# Windows: venv\Scripts\activate
# Linux/Mac: source venv/bin/activate

# Start the Streamlit app
streamlit run app/app.py
```

The application will be available at: http://localhost:8501

## Project Structure
```
student-performance-predictor/
├── app/                    # Streamlit web application
│   └── app.py             # Main application file
├── data/                  # Data files and processing
│   └── sample_students.csv # Sample dataset
├── notebooks/             # Jupyter notebooks for exploration
│   └── 01_data_exploration.ipynb
├── src/                   # Source code modules
│   ├── data/             # Data loading and preprocessing
│   │   ├── __init__.py
│   │   └── load_data.py
│   └── models/           # ML model training and prediction
│       ├── __init__.py
│       └── train.py
├── tests/                # Unit tests (to be created)
├── docs/                 # Documentation (to be created)
├── models/               # Saved ML models
├── requirements.txt      # Python dependencies
├── Dockerfile           # Docker configuration
├── docker-compose.yml   # Docker Compose configuration
├── setup.bat           # Windows setup script
├── setup.ps1           # PowerShell setup script
├── simple_test.py      # Project validation test
└── README.md           # This file
```

## Data Requirements
The system accepts CSV/Excel files with the following columns:
- Student_ID (unique identifier)
- Age (numeric)
- Gender (M/F or other categories)
- Socioeconomic_Status (Low/Medium/High)
- Previous_GPA (0.0-4.0 scale)
- Attendance_Rate (0.0-1.0)
- Assignment_Score (0-100)
- Current_Grade (0-100) or At_Risk (0/1)

## Model Details
- **Primary Algorithm**: XGBoost for classification
- **Alternative Models**: Random Forest, Logistic Regression
- **Interpretability**: SHAP (SHapley Additive exPlanations)
- **Evaluation Metrics**: Accuracy, Precision, Recall, F1-score, ROC-AUC
- **Target Performance**: >85% accuracy on test data
- **Class Imbalance Handling**: SMOTE oversampling

## Ethical Considerations
- **Privacy**: Data anonymization and FERPA compliance
- **Fairness**: Bias testing across demographic groups
- **Transparency**: Explainable AI with feature importance
- **Accountability**: Human-in-the-loop decision making
- **Security**: Data encryption and access controls

## Development Workflow

### 1. Data Exploration
```bash
# Start Jupyter notebook
jupyter notebook notebooks/01_data_exploration.ipynb
```

### 2. Model Development
```bash
# Test model training
python -c "from src.models.train import test_model; test_model()"

# Or run directly
python src/models/train.py
```

### 3. Application Development
```bash
# Run the Streamlit app in development mode
streamlit run app/app.py
```

### 4. Testing
```bash
# Run project validation test
python simple_test.py
```

## API Documentation
The system provides a REST API through FastAPI (integrated with Streamlit):

### Endpoints:
- `POST /predict`: Make predictions on student data
- `GET /model-info`: Get model metadata and performance
- `POST /train`: Retrain model with new data
- `GET /health`: Health check endpoint

## Deployment Options

### 1. Local Deployment
```bash
streamlit run app/app.py
```

### 2. Docker Deployment
```bash
docker-compose up --build -d
```

### 3. Cloud Deployment
- **Streamlit Cloud**: Direct deployment from GitHub
- **AWS/Azure/GCP**: Container deployment
- **Heroku**: Simple app deployment

## Project Timeline (8 Weeks)
1. **Weeks 1-2**: Data pipeline and exploration
2. **Weeks 3-4**: Model development and tuning
3. **Week 5**: Interpretability and fairness testing
4. **Week 6**: Prototype UI development
5. **Week 7**: User testing and evaluation
6. **Week 8**: Documentation and deployment

## Contributing
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Write tests
5. Submit a pull request

## License
This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments
- UCI Student Performance Dataset
- Open University Learning Analytics Dataset
- SHAP library for model interpretability
- Streamlit for web application framework
- Scikit-learn and XGBoost for machine learning

## Support
For issues and questions:
1. Check the documentation
2. Open an issue on GitHub
3. Contact the development team

## Roadmap
- [ ] Add more ML models for comparison
- [ ] Implement real-time data streaming
- [ ] Add advanced visualization dashboards
- [ ] Integrate with Learning Management Systems (LMS)
- [ ] Mobile app development
- [ ] Multi-language support
- [ ] Advanced privacy features (differential privacy)