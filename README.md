# Diabetes Risk Prediction Dashboard

This project develops a modern, interactive web application for predicting diabetes risk based on various health indicators. It leverages a pre-trained machine learning model to provide real-time predictions, personalized health recommendations, and insightful visualizations.

## Features

- **Intuitive User Interface**: A medical-themed dashboard with a clean, responsive design, smooth animations, and professional typography.
- **Real-time Prediction**: Input key health metrics to receive an immediate diabetes risk assessment.
- **AI Insights**: Includes confidence scores, feature importance explanations, and SHAP-style visualizations for model interpretability.
- **Interactive Dashboard**: Visualizes health analytics, prediction history, and model performance metrics (ROC curve, confusion matrix).
- **Personalized Recommendations**: Offers health advice based on the prediction results.
- **Downloadable Reports**: Generate a PDF report summarizing the prediction and recommendations.
- **Dark/Light Mode**: User-friendly interface with toggleable themes.
- **Deployment Ready**: Optimized folder structure, `requirements.txt`, and deployment instructions for easy setup.

## Project Structure

```
 diabetes_dashboard/
 ├── README.md
 ├── requirements.txt
 ├── app.py (Main Streamlit application)
 ├── backend/
 │   ├── __init__.py
 │   ├── model_loader.py
 │   ├── predictor.py
 │   ├── explainer.py
 │   └── pdf_generator.py
 ├── frontend/
 │   ├── app.py (Streamlit UI components)
 │   └── styles/
 │       └── main.css
 ├── assets/
 │   ├── images/ (Charts, logos, icons)
 │   └── fonts/
 ├── model/
 │   ├── diabetes_model.pkl
 │   └── medians.pkl
 ├── data/
 │   └── cleaned_diabetes.csv
 └── utils/
     └── __init__.py
```

## Setup and Installation

(To be filled after development)

## Usage

(To be filled after development)

## Technologies Used

- Python
- Streamlit
- Scikit-learn
- Pandas, NumPy
- Matplotlib, Seaborn
- SHAP (for explanations)
- FPDF (for PDF generation)

## Contributors

- Manus AI
