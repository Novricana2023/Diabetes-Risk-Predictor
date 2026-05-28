def get_recommendations(prediction_result, features):
    """
    Generates personalized health recommendations based on prediction results and patient features.
    """
    recommendations = []
    
    if prediction_result['prediction'] == "Diabetic" or prediction_result['risk_level'] == "High Risk":
        recommendations.append("Consult a healthcare professional for personalized advice and management.")
        if features['glucose'] > 140:
            recommendations.append("Focus on managing blood sugar levels through diet and exercise.")
        if features['bmi'] > 25:
            recommendations.append("Consider weight management strategies to improve health outcomes.")
        if features['blood_pressure'] > 80:
            recommendations.append("Monitor blood pressure and discuss with your doctor.")
    elif prediction_result['risk_level'] == "Medium Risk":
        recommendations.append("Adopt a healthier lifestyle: balanced diet, regular physical activity, and stress management.")
        if features['glucose'] > 100:
            recommendations.append("Reduce intake of sugary foods and refined carbohydrates.")
    else:
        recommendations.append("Maintain your healthy lifestyle to continue preventing future risks.")
        
    return recommendations
