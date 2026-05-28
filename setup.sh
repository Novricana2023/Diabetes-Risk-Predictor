#!/bin/bash
# Public setup script for Diabetes Dashboard

echo "Installing dependencies..."
sudo pip3 install streamlit pandas numpy scikit-learn matplotlib seaborn plotly fpdf shap imbalanced-learn

echo "Starting the Diabetes Risk Predictor Dashboard..."
streamlit run app.py
