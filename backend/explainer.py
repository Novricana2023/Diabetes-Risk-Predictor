import shap
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

def generate_shap_explanation(model, input_data, feature_names, output_path):
    """
    Generates a SHAP force plot or summary plot to explain the model's prediction.
    """
    # Create a SHAP explainer
    # Note: Using KernelExplainer for general models or TreeExplainer for tree-based models
    # Since we don't know the exact model type, KernelExplainer is safer but slower.
    # If the model is a tree-based model (e.g., RandomForest, XGBoost), TreeExplainer is preferred.
    
    # For simplicity in this environment, we'll try to use a representative sample for background data
    # In a real app, you'd use a portion of the training data.
    
    # Using a dummy background for demonstration if training data isn't easily accessible
    background_data = np.zeros((1, len(feature_names))) 
    
    try:
        explainer = shap.TreeExplainer(model)
        shap_values = explainer.shap_values(input_data)
    except:
        explainer = shap.KernelExplainer(model.predict_proba, background_data)
        shap_values = explainer.shap_values(input_data)

    # Plotting
    plt.figure(figsize=(10, 6))
    if isinstance(shap_values, list):
        # For classification, shap_values is a list [negative_class, positive_class]
        shap.summary_plot(shap_values[1], input_data, feature_names=feature_names, show=False)
    else:
        shap.summary_plot(shap_values, input_data, feature_names=feature_names, show=False)
    
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()
