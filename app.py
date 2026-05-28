import streamlit as st
import pandas as pd
import numpy as np
import pickle
import os
import sys
from pathlib import Path
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime
import json

# Add backend to path
sys.path.insert(0, str(Path(__file__).parent / "backend"))
sys.path.insert(0, str(Path(__file__).parent / "utils"))

from model_loader import load_artifacts
from predictor import predict_diabetes_risk
from pdf_generator import generate_report
from recommendations import get_recommendations

# ============================================================================
# PAGE CONFIGURATION
# ============================================================================
st.set_page_config(
    page_title="Diabetes Risk Predictor",
    layout="wide",
    initial_sidebar_state="expanded",
    page_icon="⚕️"
)

# ============================================================================
# PROFESSIONAL LIGHT MODE CSS WITH SMART TEXT CONTRAST
# ============================================================================
st.markdown("""
<style>
    /* Root theme variables */
    :root {
        --primary-color: #1e3a8a;
        --secondary-color: #0891b2;
        --success-color: #059669;
        --warning-color: #d97706;
        --danger-color: #dc2626;
        --light-bg: #f8fafc;
        --card-bg: #ffffff;
        --text-primary: #1f2937;
        --text-secondary: #6b7280;
        --border-color: #e5e7eb;
    }
    
    /* Light mode (default) */
    .stApp {
        background-color: #f8fafc;
    }
    
    /* Professional metric cards */
    .metric-card {
        background: linear-gradient(135deg, #1e3a8a 0%, #0891b2 100%);
        padding: 24px;
        border-radius: 12px;
        color: #ffffff !important;
        box-shadow: 0 4px 20px rgba(30, 58, 138, 0.15);
        margin: 12px 0;
        text-align: center;
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    .metric-card h3 {
        color: rgba(255, 255, 255, 0.9) !important;
        font-size: 0.95em !important;
        margin-bottom: 12px !important;
        font-weight: 600 !important;
        letter-spacing: 0.5px;
        text-transform: uppercase;
    }
    
    .metric-card h2 {
        color: #ffffff !important;
        font-size: 2.2em !important;
        font-weight: 700 !important;
        margin: 0 !important;
    }
    
    /* Risk cards */
    .risk-low {
        background: linear-gradient(135deg, #059669 0%, #10b981 100%);
        padding: 20px;
        border-radius: 10px;
        color: white !important;
        box-shadow: 0 4px 15px rgba(5, 150, 105, 0.2);
    }
    
    .risk-medium {
        background: linear-gradient(135deg, #d97706 0%, #f59e0b 100%);
        padding: 20px;
        border-radius: 10px;
        color: white !important;
        box-shadow: 0 4px 15px rgba(217, 119, 6, 0.2);
    }
    
    .risk-high {
        background: linear-gradient(135deg, #dc2626 0%, #ef4444 100%);
        padding: 20px;
        border-radius: 10px;
        color: white !important;
        box-shadow: 0 4px 15px rgba(220, 38, 38, 0.2);
    }
    
    /* Recommendation boxes */
    .recommendation-box {
        background-color: #f0f9ff;
        border-left: 5px solid #0891b2;
        padding: 16px;
        border-radius: 8px;
        margin: 16px 0;
        color: #1f2937 !important;
        border: 1px solid #cffafe;
    }
    
    .recommendation-box strong {
        color: #0891b2 !important;
    }
    
    /* Header styling */
    .header-title {
        font-size: 2.8em;
        font-weight: 800;
        color: #1e3a8a;
        margin-bottom: 8px;
        letter-spacing: -0.5px;
    }
    
    /* Section headers */
    .section-header {
        color: #1e3a8a !important;
        font-weight: 700 !important;
        border-bottom: 3px solid #0891b2;
        padding-bottom: 8px;
        margin-bottom: 16px;
    }
    
    /* Tabs styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: transparent;
    }
    
    .stTabs [data-baseweb="tab"] {
        height: 48px;
        background-color: #e5e7eb;
        border-radius: 8px 8px 0px 0px;
        padding: 12px 20px;
        color: #1f2937 !important;
        font-weight: 600;
    }
    
    .stTabs [aria-selected="true"] {
        background-color: #0891b2 !important;
        color: #ffffff !important;
    }
    
    /* Slider labels */
    .stSlider label {
        color: #1f2937 !important;
        font-weight: 600 !important;
    }
    
    /* Button styling */
    .stButton > button {
        background-color: #1e3a8a !important;
        color: white !important;
        border: none !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
        padding: 12px 24px !important;
        transition: all 0.3s ease !important;
    }
    
    .stButton > button:hover {
        background-color: #0891b2 !important;
        box-shadow: 0 4px 15px rgba(8, 145, 178, 0.3) !important;
    }
    
    /* Info/Warning/Error boxes */
    .stInfo, .stWarning, .stError, .stSuccess {
        border-radius: 8px !important;
        border: 1px solid !important;
    }
    
    .stInfo {
        background-color: #f0f9ff !important;
        border-color: #0891b2 !important;
        color: #1f2937 !important;
    }
    
    .stWarning {
        background-color: #fffbeb !important;
        border-color: #d97706 !important;
        color: #1f2937 !important;
    }
    
    .stError {
        background-color: #fef2f2 !important;
        border-color: #dc2626 !important;
        color: #1f2937 !important;
    }
    
    /* Text styling */
    p, span, label {
        color: #1f2937 !important;
    }
    
    h1, h2, h3, h4, h5, h6 {
        color: #1e3a8a !important;
    }
    
    /* Markdown text */
    .stMarkdown {
        color: #1f2937 !important;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================================
# SESSION STATE INITIALIZATION
# ============================================================================
if 'prediction_history' not in st.session_state:
    st.session_state.prediction_history = []

# ============================================================================
# LOAD MODEL AND ARTIFACTS
# ============================================================================
@st.cache_resource
def load_model_and_data():
    try:
        backend_path = Path(__file__).parent / "backend"
        model_path = backend_path / "diabetes_model.pkl"
        medians_path = backend_path / "medians.pkl"
        
        model, preprocessing_params = load_artifacts(str(model_path), str(medians_path))
        
        # Load dataset for analytics
        data_path = Path(__file__).parent / "data" / "cleaned_diabetes.csv"
        df = pd.read_csv(data_path)
        
        return model, preprocessing_params, df
    except Exception as e:
        st.error(f"Error loading model: {str(e)}")
        st.stop()

model, preprocessing_params, dataset = load_model_and_data()

# ============================================================================
# HEADER
# ============================================================================
col1, col2 = st.columns([0.95, 0.05])
with col1:
    st.markdown('<div class="header-title">⚕️ Diabetes Risk Predictor</div>', unsafe_allow_html=True)
    st.markdown("**Professional Health Assessment Dashboard**")
st.markdown("---")

# ============================================================================
# MAIN NAVIGATION TABS
# ============================================================================
tab1, tab2, tab3, tab4 = st.tabs(["📋 Prediction", "📊 Analytics", "📈 History", "ℹ️ Information"])

# ============================================================================
# TAB 1: PREDICTION
# ============================================================================
with tab1:
    st.markdown('<h3 class="section-header">Patient Health Assessment</h3>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Health Indicators")
        pregnancies = st.slider("Pregnancies", 0, 17, 2, 
                               help="Number of times pregnant")
        glucose = st.slider("Glucose Level (mg/dL)", 0, 200, 120, 
                           help="Plasma glucose concentration at 2 hours in an oral glucose tolerance test")
        blood_pressure = st.slider("Blood Pressure (mmHg)", 0, 122, 70, 
                                  help="Diastolic blood pressure")
        insulin = st.slider("Insulin Level (muU/ml)", 0, 846, 100, 
                           help="2-Hour serum insulin")
    
    with col2:
        st.markdown("#### Body Metrics")
        bmi = st.slider("BMI (Body Mass Index)", 0.0, 67.1, 30.0, 
                       help="Body Mass Index (weight in kg/(height in m)²)")
        age = st.slider("Age (Years)", 21, 81, 35, 
                       help="Age in years")
        skin_thickness = st.slider("Skin Thickness (mm)", 0, 100, 20, 
                                  help="Triceps skin fold thickness in mm")
        pedigree_function = st.slider("Diabetes Pedigree Function", 0.0, 2.5, 0.5, 
                                     help="Diabetes pedigree function")
    
    # Prediction Button
    _, col_btn, _ = st.columns([1, 1, 1])
    with col_btn:
        predict_button = st.button("▶ Analyze Risk", use_container_width=True, key="predict_btn")
    
    if predict_button:
        # Prepare features
        features = {
            'pregnancies': pregnancies,
            'glucose': glucose,
            'blood_pressure': blood_pressure,
            'skin_thickness': skin_thickness,
            'insulin': insulin,
            'bmi': bmi,
            'pedigree_function': pedigree_function,
            'age': age
        }
        
        # Make prediction
        result = predict_diabetes_risk(model, preprocessing_params, features)
        
        # Store in history
        history_entry = {
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'features': features,
            'result': result
        }
        st.session_state.prediction_history.append(history_entry)
        
        # Display Results
        st.markdown("---")
        st.markdown('<h3 class="section-header">Assessment Results</h3>', unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown(f"""
            <div class="metric-card">
                <h3>Diagnosis</h3>
                <h2>{result['prediction']}</h2>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class="metric-card">
                <h3>Risk Level</h3>
                <h2>{result['risk_level']}</h2>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown(f"""
            <div class="metric-card">
                <h3>Risk Score</h3>
                <h2>{result['risk_percentage']:.1f}%</h2>
            </div>
            """, unsafe_allow_html=True)
        
        # Risk Gauge
        st.markdown("#### Risk Assessment Gauge")
        fig_gauge = go.Figure(data=[go.Indicator(
            mode="gauge+number",
            value=result['risk_percentage'],
            domain={'x': [0, 1], 'y': [0, 1]},
            title={'text': "Diabetes Risk Score", 'font': {'size': 20, 'color': '#1e3a8a'}},
            gauge={
                'axis': {'range': [None, 100], 'tickcolor': '#1e3a8a'},
                'bar': {'color': "#1e3a8a"},
                'steps': [
                    {'range': [0, 30], 'color': "#d1fae5"},
                    {'range': [30, 60], 'color': "#fef3c7"},
                    {'range': [60, 100], 'color': "#fee2e2"}
                ],
                'threshold': {
                    'line': {'color': "#dc2626", 'width': 4},
                    'thickness': 0.75,
                    'value': 90
                }
            }
        )])
        fig_gauge.update_layout(
            height=350, 
            margin=dict(l=20, r=20, t=50, b=20),
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#1f2937', size=12)
        )
        st.plotly_chart(fig_gauge, use_container_width=True)
        
        # Risk Classification
        col1, col2, col3 = st.columns(3)
        with col1:
            st.info("✓ **Low Risk**: Below 30%")
        with col2:
            st.warning("⚠ **Medium Risk**: 30% - 60%")
        with col3:
            st.error("✗ **High Risk**: Above 60%")
        
        # Personalized Recommendations
        st.markdown("---")
        st.markdown('<h3 class="section-header">Clinical Recommendations</h3>', unsafe_allow_html=True)
        recommendations = get_recommendations(result, features)
        for i, rec in enumerate(recommendations, 1):
            st.markdown(f"""
            <div class="recommendation-box">
                <strong>Recommendation {i}:</strong> {rec}
            </div>
            """, unsafe_allow_html=True)
        
        # Download Report
        st.markdown("---")
        st.markdown('<h3 class="section-header">Generate Report</h3>', unsafe_allow_html=True)
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("⬇ Download PDF Report", use_container_width=True):
                try:
                    report_path = "/tmp/diabetes_report.pdf"
                    generate_report(features, result, recommendations, report_path)
                    with open(report_path, "rb") as pdf_file:
                        st.download_button(
                            label="⬇ Click to Download",
                            data=pdf_file,
                            file_name=f"diabetes_assessment_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf",
                            mime="application/pdf",
                            use_container_width=True
                        )
                except Exception as e:
                    st.error(f"Error generating report: {str(e)}")
        
        with col2:
            if st.button("✓ Assessment Complete", use_container_width=True):
                st.success("Assessment data saved successfully")

# ============================================================================
# TAB 2: ANALYTICS
# ============================================================================
with tab2:
    st.markdown('<h3 class="section-header">Dataset Analytics</h3>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Dataset Overview")
        c1, c2, c3 = st.columns(3)
        c1.metric("Total Records", len(dataset))
        c2.metric("Diabetic Cases", int(dataset['Outcome'].sum()))
        c3.metric("Non-Diabetic", len(dataset) - int(dataset['Outcome'].sum()))
    
    with col2:
        st.markdown("#### Outcome Distribution")
        outcome_counts = dataset['Outcome'].value_counts()
        fig_outcome = px.pie(
            values=outcome_counts.values, 
            names=['Non-Diabetic', 'Diabetic'],
            color_discrete_sequence=['#059669', '#dc2626']
        )
        fig_outcome.update_layout(
            height=300, 
            margin=dict(l=10, r=10, t=10, b=10),
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#1f2937')
        )
        st.plotly_chart(fig_outcome, use_container_width=True)
    
    # Feature Distributions
    st.markdown("#### Key Feature Analysis")
    feat_col1, feat_col2 = st.columns(2)
    
    with feat_col1:
        fig_glucose = px.histogram(
            dataset, x='Glucose', color='Outcome',
            title="Glucose Distribution",
            color_discrete_sequence=['#059669', '#dc2626']
        )
        fig_glucose.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#1f2937'),
            xaxis_title='Glucose (mg/dL)',
            yaxis_title='Frequency'
        )
        st.plotly_chart(fig_glucose, use_container_width=True)
    
    with feat_col2:
        fig_bmi = px.histogram(
            dataset, x='BMI', color='Outcome',
            title="BMI Distribution",
            color_discrete_sequence=['#059669', '#dc2626']
        )
        fig_bmi.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#1f2937'),
            xaxis_title='BMI',
            yaxis_title='Frequency'
        )
        st.plotly_chart(fig_bmi, use_container_width=True)

# ============================================================================
# TAB 3: HISTORY
# ============================================================================
with tab3:
    st.markdown('<h3 class="section-header">Assessment History</h3>', unsafe_allow_html=True)
    if not st.session_state.prediction_history:
        st.info("No assessments recorded yet. Go to the Prediction tab to start.")
    else:
        history_df = []
        for entry in st.session_state.prediction_history:
            row = {
                'Timestamp': entry['timestamp'],
                'Diagnosis': entry['result']['prediction'],
                'Risk Level': entry['result']['risk_level'],
                'Risk Score': f"{entry['result']['risk_percentage']:.1f}%"
            }
            history_df.append(row)
        
        st.dataframe(pd.DataFrame(history_df), use_container_width=True)
        
        if st.button("🗑 Clear History"):
            st.session_state.prediction_history = []
            st.rerun()

# ============================================================================
# TAB 4: INFORMATION
# ============================================================================
with tab4:
    st.markdown('<h3 class="section-header">About This Application</h3>', unsafe_allow_html=True)
    st.markdown("""
    This application uses a machine learning model trained on the Pima Indians Diabetes Dataset 
    to provide risk assessments based on clinical health indicators.
    
    #### ⚠️ Medical Disclaimer
    The assessments provided are for **educational and informational purposes only**. 
    This application does **NOT** provide medical diagnosis. Always consult with a qualified 
    healthcare professional for medical advice and diagnosis.
    
    #### Technology Stack
    - **Frontend**: Streamlit
    - **Machine Learning**: Scikit-learn (Random Forest)
    - **Data Processing**: Pandas, NumPy
    - **Visualization**: Plotly
    """)

# ============================================================================
# FOOTER
# ============================================================================
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #6b7280; font-size: 0.9em; padding: 20px;'>
    <p>⚕️ Diabetes Risk Predictor v2.0 | Professional Health Assessment Tool</p>
</div>
""", unsafe_allow_html=True)
