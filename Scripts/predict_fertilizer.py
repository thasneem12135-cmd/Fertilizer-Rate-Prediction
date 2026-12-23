
import pandas as pd
import joblib
from pathlib import Path

# Locate main project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Define folder paths
MODEL_DIR = BASE_DIR / "models"

# 1. Load the dataset
dataset_path = BASE_DIR / "Dataset" / "Fertilizer_Rate_Prediction (1).csv"
df = pd.read_csv(dataset_path)

# 2. Load the saved prediction system
system_path = MODEL_DIR / "fertilizer_prediction_system.pkl"
system = joblib.load(system_path)

model = system["model"]
preprocessor = system["preprocessor"]

# 3. Select one sample record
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

sample = X.iloc[[0]]

# 4. Preprocess the sample
sample_processed = preprocessor.transform(sample)

# 5. Predict fertilizer rate
prediction = model.predict(sample_processed)

# 6. Display results
print("\nFERTILIZER RATE PREDICTION")
print("--------------------------")

print(
    "Actual Fertilizer Rate:",
    df[target].iloc[0],
    "kg/ha"
)

print(
    "Predicted Fertilizer Rate:",
    round(prediction[0], 2),
    "kg/ha"
)

print("\nPrediction completed successfully!")
