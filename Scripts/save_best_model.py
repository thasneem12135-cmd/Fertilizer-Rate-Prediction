
import joblib
from pathlib import Path

# Locate main project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Define model folder
MODEL_DIR = BASE_DIR / "models"

# 1. Load the best trained model
best_model_path = MODEL_DIR / "random_forest.pkl"
best_model = joblib.load(best_model_path)

# 2. Load preprocessing pipeline
preprocessor_path = MODEL_DIR / "preprocessor.pkl"
preprocessor = joblib.load(preprocessor_path)

# 3. Combine model and preprocessing pipeline
prediction_system = {
    "model": best_model,
    "preprocessor": preprocessor
}

# 4. Save complete prediction system
output_path = MODEL_DIR / "fertilizer_prediction_system.pkl"

joblib.dump(prediction_system, output_path)

print("Best model saved successfully!")
print("Preprocessing pipeline saved successfully!")
print("Final prediction system created!")
print("Saved at:", output_path)
