from fastapi import FastAPI

from database import engine, Base
from user_management import router as auth_router
from admin_management import router as admin_router
from dashboard import router as dashboard_router
from prediction import router as prediction_router

# Import models so SQLAlchemy can register the tables
import models


# Create database tables
Base.metadata.create_all(bind=engine)


# Create FastAPI application
app = FastAPI(
    title="Fertilizer Rate Prediction API",
    description="AI-based fertilizer rate prediction and user management system.",
    version="1.0.0"
)


# Include authentication routes
app.include_router(auth_router)

# Include admin user management routes
app.include_router(admin_router)

# Include dashboard routes
app.include_router(dashboard_router)

# Include fertilizer prediction routes
app.include_router(prediction_router)


# Landing endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to Fertilizer Rate Prediction System",
        "purpose": "Predict recommended fertilizer application rates using machine learning.",
        "status": "API is running successfully"
    }