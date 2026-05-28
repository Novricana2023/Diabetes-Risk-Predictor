# Deployment Instructions for Diabetes Risk Predictor

This document outlines the steps to deploy the Diabetes Risk Predictor web application.

## 1. Project Structure

The project is organized as follows:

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

## 2. Local Setup

To run the application locally, follow these steps:

1.  **Clone the repository** (if applicable):
    ```bash
    git clone <repository_url>
    cd diabetes_dashboard
    ```

2.  **Create a virtual environment** (recommended):
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Run the Streamlit application**:
    ```bash
    streamlit run app.py
    ```
    The application will open in your web browser, usually at `http://localhost:8501`.

## 3. Deployment to Cloud Platforms (e.g., Streamlit Community Cloud, Heroku, AWS EC2)

### Streamlit Community Cloud

1.  **Push your project to a GitHub repository.** Ensure `app.py`, `requirements.txt`, and the `backend`, `model`, `data`, `assets`, `utils` directories are included.
2.  Go to [Streamlit Community Cloud](https://share.streamlit.io/) and sign in.
3.  Click on "New app" and select your repository, branch, and `app.py` as the main file.
4.  Click "Deploy!" Streamlit will automatically install dependencies from `requirements.txt` and run your app.

### General Deployment Considerations

-   **Environment Variables**: If your application uses any sensitive information (e.g., API keys), use environment variables instead of hardcoding them.
-   **Resource Allocation**: Ensure your deployment platform provides sufficient CPU, memory, and storage for the application and model files.
-   **Continuous Integration/Continuous Deployment (CI/CD)**: For production deployments, consider setting up CI/CD pipelines to automate testing and deployment processes.
-   **Dockerization**: For more complex deployments or to ensure environment consistency, you can containerize your application using Docker.

    **Example `Dockerfile`:**
    ```dockerfile
    FROM python:3.9-slim

    WORKDIR /app

    COPY requirements.txt ./requirements.txt
    RUN pip install -r requirements.txt

    COPY . .

    EXPOSE 8501

    CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
    ```

    Build and run with:
    ```bash
    docker build -t diabetes-predictor .
    docker run -p 8501:8501 diabetes-predictor
    ```

## 4. Troubleshooting

-   **Dependency Issues**: If the app fails to start, double-check `requirements.txt` for any missing or incorrect package versions.
-   **File Paths**: Ensure all model, data, and asset file paths are correct relative to `app.py` in the deployed environment.
-   **Port Conflicts**: If running locally, ensure port 8501 is not already in use.

This guide should help you get your Diabetes Risk Predictor deployed successfully. If you encounter further issues, refer to the Streamlit documentation or relevant platform-specific guides.
