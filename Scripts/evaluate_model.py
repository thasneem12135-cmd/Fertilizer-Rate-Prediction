
import numpy as np
import joblib
import pandas as pd
from pathlib import Path

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# Locate main project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Define folder paths
MODEL_DIR = BASE_DIR / "models"
RESULT_DIR = BASE_DIR / "outputs" / "results"

RESULT_DIR.mkdir(parents=True, exist_ok=True)

# 1. Load testing data
data_path = RESULT_DIR / "processed_data.npz"
data = np.load(data_path)

X_test = data["X_test"]
y_test = data["y_test"]

# 2. Load trained models
models = {
    "Linear Regression": joblib.load(MODEL_DIR / "linear_regression.pkl"),
    "Decision Tree": joblib.load(MODEL_DIR / "decision_tree.pkl"),
    "Random Forest": joblib.load(MODEL_DIR / "random_forest.pkl")
}

results = []

# 3. Evaluate each model
for name, model in models.items():

    y_pred = model.predict(X_test)

    mae = mean_absolute_error(y_test, y_pred)
    mse = mean_squared_error(y_test, y_pred)
    rmse = np.sqrt(mse)
    r2 = r2_score(y_test, y_pred)

    results.append({
        "Model": name,
        "MAE": mae,
        "MSE": mse,
        "RMSE": rmse,
        "R2 Score": r2
    })

# 4. Display evaluation results
results_df = pd.DataFrame(results)

print("\nMODEL EVALUATION RESULTS")
print(results_df.to_string(index=False))

# 5. Save results in outputs/results
results_path = RESULT_DIR / "model_evaluation_results.csv"
results_df.to_csv(results_path, index=False)

print("\nEvaluation completed successfully!")
print("Results saved at:", results_path)
