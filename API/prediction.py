
from pathlib import Path

import joblib
import numpy as np
import pandas as pd

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from authentication import get_current_user
from models import User, PredictionHistory
from schemas import (
    FertilizerPredictionRequest,
    FertilizerPredictionResponse
)


# --------------------------------
# 1. LOAD TRAINED MODEL
# --------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "Models" / "random_forest_round2_model.pkl"

prediction_system = joblib.load(MODEL_PATH)

model = prediction_system["model"]
preprocessor = prediction_system["preprocessor"]
selected_features = prediction_system["selected_features"]

print("Fertilizer prediction model loaded successfully!")
print("Model:", type(model).__name__)
print("Preprocessor:", type(preprocessor).__name__)
print("Selected features:", len(selected_features))


# --------------------------------
# 2. CREATE PREDICTION INPUT
# --------------------------------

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


# --------------------------------
# 3. PREDICT FERTILIZER RATE
# --------------------------------

def predict_fertilizer_rate(data):

    input_data = create_prediction_input(data)

    transformed_data = preprocessor.transform(input_data)

    prediction = model.predict(transformed_data)[0]

    return round(float(prediction), 2)


# --------------------------------
# 4. CREATE PREDICTION ROUTER
# --------------------------------

router = APIRouter(
    prefix="/prediction",
    tags=["Fertilizer Prediction"]
)


# --------------------------------
# 5. PREDICT AND SAVE RESULT
# --------------------------------

@router.post(
    "/predict",
    response_model=FertilizerPredictionResponse
)
def predict(
    data: FertilizerPredictionRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    predicted_rate = predict_fertilizer_rate(data)

    prediction_record = PredictionHistory(
        user_id=current_user.id,
        input_data=data.model_dump(),
        predicted_fertilizer_rate_kg_ha=predicted_rate
    )

    db.add(prediction_record)
    db.commit()
    db.refresh(prediction_record)

    return {
        "prediction_id": prediction_record.id,
        "predicted_fertilizer_rate_kg_ha": predicted_rate,
        "message": "Fertilizer rate predicted and saved successfully"
    }


# --------------------------------
# 6. GET PREDICTION DETAILS
# --------------------------------

@router.get("/{prediction_id}")
def get_prediction_details(
    prediction_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    prediction_record = db.query(PredictionHistory).filter(
        PredictionHistory.id == prediction_id,
        PredictionHistory.user_id == current_user.id
    ).first()

    if not prediction_record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Prediction not found"
        )

    return {
        "prediction_id": prediction_record.id,
        "user_id": prediction_record.user_id,
        "input_data": prediction_record.input_data,
        "predicted_fertilizer_rate_kg_ha": (
            prediction_record.predicted_fertilizer_rate_kg_ha
        ),
        "created_at": prediction_record.created_at,
        "message": "Prediction details retrieved successfully"
    }
