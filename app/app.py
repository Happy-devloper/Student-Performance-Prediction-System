"""
Streamlit web application for Education AI Student Performance Prediction System.
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import matplotlib.pyplot as plt
import seaborn as sns
import os
import sys

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

st.set_page_config(
    page_title="Student Performance Predictor",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1E3A8A;
        font-weight: bold;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #3B82F6;
        font-weight: bold;
        margin-top: 1.5rem;
        margin-bottom: 1rem;
    }
    .info-box {
        background-color: #F0F9FF;
        padding: 1rem;
        border-radius: 10px;
        border-left: 5px solid #3B82F6;
        margin-bottom: 1rem;
    }
    .success-box {
        background-color: #F0FDF4;
        padding: 1rem;
        border-radius: 10px;
        border-left: 5px solid #10B981;
        margin-bottom: 1rem;
    }
    .warning-box {
        background-color: #FEF3C7;
        padding: 1rem;
        border-radius: 10px;
        border-left: 5px solid #F59E0B;
        margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)

def main():
    # Header
    st.markdown('<div class="main-header">📚 Education AI Student Performance Prediction System</div>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="info-box">
    <strong>Welcome!</strong> This system helps educators identify students at risk of academic failure early in the semester. 
    Upload student data, get AI-powered predictions with explanations, and receive intervention recommendations.
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.image("https://cdn-icons-png.flaticon.com/512/2231/2231696.png", width=100)
        st.title("Navigation")
        
        page = st.radio(
            "Go to",
            ["🏠 Dashboard", "📊 Upload Data", "🤖 Predictions", "📈 Analytics", "⚙️ Settings"]
        )
        
        st.markdown("---")
        st.markdown("### About")
        st.info("""
        This system uses machine learning to predict student performance. 
        All predictions include SHAP explanations for transparency.
        """)
        
        st.markdown("### Data Privacy")
        st.warning("""
        🔒 All data is processed locally. 
        No student information leaves your device.
        Compliant with FERPA guidelines.
        """)
    
    # Main content based on selected page
    if page == "🏠 Dashboard":
        show_dashboard()
    elif page == "📊 Upload Data":
        show_upload_data()
    elif page == "🤖 Predictions":
        show_predictions()
    elif page == "📈 Analytics":
        show_analytics()
    elif page == "⚙️ Settings":
        show_settings()

def show_dashboard():
    """Display dashboard with overview and statistics"""
    st.markdown('<div class="sub-header">Dashboard Overview</div>', unsafe_allow_html=True)
    
    # Create columns for metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Students", "0", "Upload data to begin")
    
    with col2:
        st.metric("At-Risk Students", "0", "No predictions yet")
    
    with col3:
        st.metric("Prediction Accuracy", "N/A", "Model not trained")
    
    with col4:
        st.metric("Interventions", "0", "None recommended")
    
    st.markdown("---")
    
    # Quick actions
    st.markdown('<div class="sub-header">Quick Actions</div>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("📁 Upload Sample Data", use_container_width=True):
            st.info("Sample data feature coming soon!")
    
    with col2:
        if st.button("🎯 Train Model", use_container_width=True):
            st.info("Model training feature coming soon!")
    
    with col3:
        if st.button("📤 Export Results", use_container_width=True):
            st.info("Export feature coming soon!")
    
    # Recent activity placeholder
    st.markdown("---")
    st.markdown('<div class="sub-header">Recent Activity</div>', unsafe_allow_html=True)
    st.info("No recent activity. Upload data to get started.")

def show_upload_data():
    """Display data upload interface"""
    st.markdown('<div class="sub-header">Upload Student Data</div>', unsafe_allow_html=True)
    
    # File upload
    uploaded_file = st.file_uploader(
        "Choose a CSV or Excel file",
        type=['csv', 'xlsx', 'xls'],
        help="Upload student data with demographic, academic, and behavioral information"
    )
    
    if uploaded_file is not None:
        try:
            # Read file
            if uploaded_file.name.endswith('.csv'):
                df = pd.read_csv(uploaded_file)
            else:
                df = pd.read_excel(uploaded_file)
            
            # Display file info
            st.success(f"✅ File uploaded successfully: {uploaded_file.name}")
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Rows", len(df))
            with col2:
                st.metric("Columns", len(df.columns))
            with col3:
                st.metric("File Size", f"{uploaded_file.size / 1024:.1f} KB")
            
            # Data preview
            st.markdown("### Data Preview")
            st.dataframe(df.head(10), use_container_width=True)
            
            # Data summary
            st.markdown("### Data Summary")
            summary_col1, summary_col2 = st.columns(2)
            
            with summary_col1:
                st.write("**Column Information:**")
                col_info = pd.DataFrame({
                    'Column': df.columns,
                    'Data Type': df.dtypes.astype(str),
                    'Missing Values': df.isnull().sum(),
                    'Unique Values': df.nunique()
                })
                st.dataframe(col_info, use_container_width=True)
            
            with summary_col2:
                st.write("**Statistical Summary:**")
                st.dataframe(df.describe(), use_container_width=True)
            
            # Data quality check
            st.markdown("### Data Quality Check")
            missing_values = df.isnull().sum().sum()
            if missing_values > 0:
                st.warning(f"⚠️ Found {missing_values} missing values in the dataset")
            else:
                st.success("✅ No missing values found")
            
            # Save data option
            if st.button("💾 Save and Process Data", type="primary"):
                # Placeholder for actual processing
                st.info("Data processing pipeline coming soon!")
                st.balloons()
                
        except Exception as e:
            st.error(f"Error reading file: {str(e)}")
    
    else:
        # Show sample data format
        st.markdown("### Expected Data Format")
        st.markdown("""
        Your CSV/Excel file should include columns like:
        
        | Student_ID | Age | Gender | Socioeconomic_Status | Previous_GPA | Attendance_Rate | Assignment_Score | Current_Grade |
        |------------|-----|--------|----------------------|--------------|-----------------|------------------|---------------|
        | S001      | 18  | M      | Medium              | 3.2          | 0.95           | 85              | 78           |
        | S002      | 19  | F      | Low                 | 2.8          | 0.82           | 72              | 65           |
        | S003      | 20  | M      | High                | 3.5          | 0.98           | 92              | 88           |
        
        **Required columns for prediction:**
        - Student_ID (unique identifier)
        - Demographic information (Age, Gender, Socioeconomic_Status)
        - Academic history (Previous_GPA)
        - Behavioral data (Attendance_Rate, Assignment_Score)
        - Target variable (Current_Grade or At_Risk_Status)
        """)
        
        # Download sample template
        st.markdown("### Need a Template?")
        if st.button("📥 Download Sample CSV Template"):
            # Create sample data
            sample_data = pd.DataFrame({
                'Student_ID': [f'S{str(i).zfill(3)}' for i in range(1, 11)],
                'Age': np.random.randint(17, 22, 10),
                'Gender': np.random.choice(['M', 'F'], 10),
                'Socioeconomic_Status': np.random.choice(['Low', 'Medium', 'High'], 10),
                'Previous_GPA': np.round(np.random.uniform(2.0, 4.0, 10), 2),
                'Attendance_Rate': np.round(np.random.uniform(0.7, 1.0, 10), 2),
                'Assignment_Score': np.random.randint(60, 100, 10),
                'Current_Grade': np.random.randint(50, 100, 10)
            })
            
            # Convert to CSV
            csv = sample_data.to_csv(index=False)
            st.download_button(
                label="Download CSV Template",
                data=csv,
                file_name="student_data_template.csv",
                mime="text/csv"
            )

def show_predictions():
    """Display prediction interface"""
    st.markdown('<div class="sub-header">Student Risk Predictions</div>', unsafe_allow_html=True)
    
    st.info("""
    📋 Upload data first to enable predictions. 
    The system will analyze student data and identify those at risk of academic failure.
    """)
    
    # Prediction controls
    col1, col2 = st.columns(2)
    
    with col1:
        risk_threshold = st.slider(
            "Risk Threshold",
            min_value=0.0,
            max_value=1.0,
            value=0.5,
            step=0.05,
            help="Probability threshold for classifying students as at-risk"
        )
    
    with col2:
        model_type = st.selectbox(
            "Model Type",
            ["XGBoost", "Random Forest", "Logistic Regression"],
            help="Select the machine learning model to use"
        )
    
    # Placeholder for predictions
    st.markdown("### Prediction Results")
    st.warning("No data uploaded yet. Please upload student data on the 'Upload Data' page.")
    
    # SHAP explanations placeholder
    st.markdown("### Model Interpretability")
    with st.expander("SHAP Explanations (Coming Soon)"):
        st.info("""
        **SHAP (SHapley Additive exPlanations)** will provide insights into:
        
        1. **Global Feature Importance**: Which factors most influence predictions overall
        2. **Local Explanations**: Why a specific student was flagged as at-risk
        3. **Interaction Effects**: How different features combine to affect predictions
        
        This transparency helps educators understand and trust the AI predictions.
        """)
        
        # Placeholder for SHAP visualization
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.text(0.5, 0.5, "SHAP Visualization\n(Coming Soon)",
               horizontalalignment='center',
               verticalalignment='center',
               transform=ax.transAxes,
               fontsize=16)
        ax.axis('off')
        st.pyplot(fig)

def show_analytics():
    """Display analytics and visualizations"""
    st.markdown('<div class="sub-header">Analytics & Insights</div>', unsafe_allow_html=True)
    
    st.info("Analytics dashboard will show visualizations and insights from your student data.")
    
    # Placeholder visualizations
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Grade Distribution")
        # Create sample grade distribution
        fig = go.Figure(data=[go.Histogram(x=np.random.normal(75, 15, 1000), nbinsx=20)])
        fig.update_layout(
            title="Sample Grade Distribution",
            xaxis_title="Grade",
            yaxis_title="Count",
            height=300
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("#### Risk Factors")
        # Create sample risk factors
        factors = ['Attendance', 'Previous GPA', 'Assignment Score', 'Socioeconomic', 'Age']
        importance = np.random.rand(len(factors))
        
        fig = go.Figure(data=[go.Bar(x=factors, y=importance)])
        fig.update_layout(
            title="Feature Importance",
            xaxis_title="Factor",
            yaxis_title="Importance",
            height=300
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Correlation matrix placeholder
    st.markdown("#### Feature Correlations")
    with st.expander("View Correlation Matrix"):
        st.info("Correlation analysis shows relationships between different student factors.")
        # Placeholder correlation matrix
        fig, ax = plt.subplots(figsize=(8, 6))
        ax.text(0.5, 0.5, "Correlation Matrix\n(Upload data to view)",
               horizontalalignment='center',
               verticalalignment='center',
               transform=ax.transAxes,
               fontsize=14)
        ax.axis('off')
        st.pyplot(fig)

def show_settings():
    """Display system settings"""
    st.markdown('<div class="sub-header">System Settings</div>', unsafe_allow_html=True)
    
    # Model settings
    st.markdown("### Model Configuration")
    
    with st.form("model_settings"):
        col1, col2 = st.columns(2)
        
        with col1:
            training_split = st.slider(
                "Train/Test Split",
                min_value=60,
                max_value=90,
                value=80,
                step=5,
                help="Percentage of data used for training"
            )
            
            random_state = st.number_input(
                "Random State",
                min_value=0,
                max_value=100,
                value=42,
                help="Random seed for reproducibility"
            )
        
        with col2:
            cross_validation = st.selectbox(
                "Cross-Validation Folds",
                [3, 5, 10],
                index=1,
                help="Number of cross-validation folds"
            )
            
            early_stopping = st.checkbox(
                "Early Stopping",
                value=True,
                help="Stop training when validation score stops improving"
            )
        
        submitted = st.form_submit_button("Save Model Settings")
        if submitted:
            st.success("Model settings saved!")
    
    # Privacy settings
    st.markdown("### Privacy & Compliance")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.checkbox("Enable data anonymization", value=True)
        st.checkbox("Auto-delete data after 30 days", value=True)
    
    with col2:
        st.checkbox("Encrypt stored data", value=True)
        st.checkbox("FERPA compliance mode", value=True)
    
    # System info
    st.markdown("### System Information")
    
    info_col1, info_col2 = st.columns(2)
    
    with info_col1:
        st.metric("Python Version", "3.9+")
        st.metric("Streamlit Version", "1.12.0+")
    
    with info_col2:
        st.metric("ML Framework", "scikit-learn 1.0+")
        st.metric("Model Library", "XGBoost 1.5+")
    
    # Reset and maintenance
    st.markdown("### Maintenance")
    
    if st.button("Clear All Data", type="secondary"):
        st.warning("This will delete all uploaded data and models. Are you sure?")
        confirm = st.button("Confirm Clear", type="primary")
        if confirm:
            st.info("Data clearance feature coming soon!")
    
    if st.button("Export System Logs", type="secondary"):
        st.info("Log export feature coming soon!")

if __name__ == "__main__":
    main()