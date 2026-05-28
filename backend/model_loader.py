import pickle
import os

def load_artifacts(model_path, medians_path):
    """
    Loads the trained model and preprocessing parameters from the specified paths.
    """
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"Model file not found at {model_path}.")
    if not os.path.exists(medians_path):
        raise FileNotFoundError(f"Medians file not found at {medians_path}.")

    with open(model_path, 'rb') as file:
        model = pickle.load(file)
    with open(medians_path, 'rb') as file:
        preprocessing_params = pickle.load(file)
        
    return model, preprocessing_params
