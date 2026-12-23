
import pandas as pd
import joblib
from pathlib import Path

# Locate main project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Define folder paths
MODEL_DIR = BASE_DIR / "models"

# 1. Load the original dataset
dataset_path = BASE_DIR / "Dataset" / "Fertilizer_Rate_Prediction (1).csv"
df = pd.read_csv(dataset_path)

# 2. Load the saved prediction system
system_path = MODEL_DIR / "fertilizer_prediction_system.pkl"
system = joblib.load(system_path)

model = system["model"]
preprocessor = system["preprocessor"]

# 3. Select one sample field record
target = "Recommended_Fertilizer_Rate_kg_ha"

exclude_columns = [
    target,
    "Field_Application_Reference",
    "Recommendation_Date",
    "Fertilizer_Product_Type",
    "Fertilizer_Nutrient_Content_Percent",
    "Application_Method",
    "Application_Equipment_Type",
    "Equipment_Age_Years",
    "Equipment_Calibration_Index",
    "Application_Speed_km_h",
    "Working_Width_m",
    "Fertilizer_Flow_Rate_kg_min",
    "GPS_Accuracy_Index",
    "Variable_Rate_Application_Flag",
    "Fertilizer_Budget",
    "Fertilizer_Unit_Price"
]

X = df.drop(columns=exclude_columns, errors="ignore")

# Select the first field record
new_field = X.iloc[[0]].copy()

# 4. Allow user to edit field details
print("\nEDIT FIELD DETAILS")
print("------------------")

new_field.loc[:, "Soil_pH"] = float(
    input("Enter Soil pH (default 6.08): ") or 6.08
)

new_field.loc[:, "Soil_Nitrogen_mg_kg"] = float(
    input("Enter Soil Nitrogen (default 54.79): ") or 54.79
)

new_field.loc[:, "Soil_Phosphorus_mg_kg"] = float(
    input("Enter Soil Phosphorus (default 23.75): ") or 23.75
)

new_field.loc[:, "Soil_Moisture_Percent"] = float(
    input("Enter Soil Moisture (default 30): ") or 30
)

new_field.loc[:, "Field_Area_Hectares"] = float(
    input("Enter Field Area (default 32.11): ") or 32.11
)

# 5. Predict fertilizer rate
processed_field = preprocessor.transform(new_field)
prediction = model.predict(processed_field)

# 6. Display prediction
print("\nFERTILIZER RATE PREDICTION")
print("--------------------------")

print(
    "Predicted Fertilizer Rate:",
    round(prediction[0], 2),
    "kg/ha"
)
