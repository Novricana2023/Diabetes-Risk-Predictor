import numpy as np

def predict_diabetes_risk(model, preprocessing_params, features):
    """
    Makes a diabetes risk prediction based on the provided health indicators.
    """
    # Feature order: ['Pregnancies', 'Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI', 'DiabetesPedigreeFunction', 'Age']
    # If skin thickness and pedigree function are not provided, use medians from preprocessing_params
    skin_thickness = features.get('skin_thickness', preprocessing_params['SKIN_THICKNESS_MEDIAN'])
    pedigree_function = features.get('pedigree_function', preprocessing_params['DIABETES_PEDIGREE_FUNCTION_MEDIAN'])

    input_data = np.array([
        features['pregnancies'],
        features['glucose'],
        features['blood_pressure'],
        skin_thickness,
        features['insulin'],
        features['bmi'],
        pedigree_function,
        features['age']
    ]).reshape(1, -1)

    risk_probability = model.predict_proba(input_data)[:, 1][0]
    risk_percentage = risk_probability * 100
    prediction = model.predict(input_data)[0]

    if risk_percentage < 30:
        risk_level = "Low Risk"
        risk_color = "green"
    elif risk_percentage < 60:
        risk_level = "Medium Risk"
        risk_color = "orange"
    else:
        risk_level = "High Risk"
        risk_color = "red"

    outcome_text = "Diabetic" if prediction == 1 else "Non-Diabetic"

    return {
        "prediction": outcome_text,
        "risk_percentage": risk_percentage,
        "risk_level": risk_level,
        "risk_color": risk_color,
        "probability": risk_probability
    }
