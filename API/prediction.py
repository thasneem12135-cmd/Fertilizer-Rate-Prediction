from pathlib import Path
import joblib


# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Final trained model path
MODEL_PATH = BASE_DIR / "Models" / "random_forest_round2_model.pkl"


# Load the complete prediction system
prediction_system = joblib.load(MODEL_PATH)

# Extract model components
model = prediction_system["model"]
preprocessor = prediction_system["preprocessor"]
selected_features = prediction_system["selected_features"]


print("Fertilizer prediction model loaded successfully!")
print("Model:", type(model).__name__)
print("Preprocessor:", type(preprocessor).__name__)
print("Selected features:", len(selected_features))

import numpy as np
import pandas as pd


# Prepare input data for prediction
def create_prediction_input(data):

    total_soil_nutrients = (
        data.nitrogen + data.phosphorus + data.potassium
    )

    nitrogen_phosphorus_ratio = (
        data.nitrogen / data.phosphorus
        if data.phosphorus != 0 else np.nan
    )

    phosphorus_potassium_ratio = (
        data.phosphorus / data.potassium
        if data.potassium != 0 else np.nan
    )

    input_data = pd.DataFrame([{
        "Crop_Season_Stage": data.crop_stage,
        "Primary_Crop_Type": data.crop_type,
        "Soil_Nitrogen_mg_kg": data.nitrogen,
        "Soil_Phosphorus_mg_kg": data.phosphorus,
        "Total_Soil_Nutrients": total_soil_nutrients,
        "Pest_Pressure_Index": data.pest_pressure,
        "Soil_Potassium_mg_kg": data.potassium,
        "Weed_Pressure_Index": data.weed_pressure,
        "Crop_Health_Index": data.crop_health,
        "Nitrogen_Phosphorus_Ratio": nitrogen_phosphorus_ratio,
        "Target_Yield_Tonnes_Ha": data.target_yield,
        "Micronutrient_Adequacy_Index": data.micronutrient_adequacy,
        "Soil_Moisture_Percent": data.soil_moisture,
        "Historical_Yield_Tonnes_Ha": data.historical_yield,
        "Field_Compaction_Index": data.field_compaction,
        "Phosphorus_Potassium_Ratio": phosphorus_potassium_ratio
    }])

    return input_data[selected_features]

# Predict recommended fertilizer rate
def predict_fertilizer_rate(data):

    # Prepare input features
    input_data = create_prediction_input(data)

    # Apply preprocessing
    transformed_data = preprocessor.transform(input_data)

    # Generate prediction
    prediction = model.predict(transformed_data)[0]

    # Return rounded prediction
    return round(float(prediction), 2)


from fastapi import APIRouter, Depends
from authentication import get_current_user
from models import User
from schemas import (
    FertilizerPredictionRequest,
    FertilizerPredictionResponse
)


# Create prediction router
router = APIRouter(
    prefix="/prediction",
    tags=["Fertilizer Prediction"]
)


# Fertilizer prediction endpoint
@router.post(
    "/predict",
    response_model=FertilizerPredictionResponse
)
def predict(
    data: FertilizerPredictionRequest,
    current_user: User = Depends(get_current_user)
):

    predicted_rate = predict_fertilizer_rate(data)

    return {
        "predicted_fertilizer_rate_kg_ha": predicted_rate,
        "message": "Fertilizer rate predicted successfully"
    }