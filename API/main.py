
from fastapi import FastAPI

app = FastAPI(
    title="Fertilizer Rate Prediction API",
    description="An AI-based application for predicting recommended fertilizer rates.",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to Fertilizer Rate Prediction System",
        "purpose": "Predict recommended fertilizer application rates using machine learning.",
        "status": "API is running successfully"
    }
