
import numpy as np
import joblib
from pathlib import Path

from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor

# Locate main project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Define folder paths
MODEL_DIR = BASE_DIR / "models"
RESULT_DIR = BASE_DIR / "outputs" / "results"

MODEL_DIR.mkdir(parents=True, exist_ok=True)

# 1. Load preprocessed data
data_path = RESULT_DIR / "processed_data.npz"
data = np.load(data_path)

X_train = data["X_train"]
y_train = data["y_train"]

# 2. Create machine learning models
models = {
    "Linear Regression": LinearRegression(),

    "Decision Tree": DecisionTreeRegressor(
        max_depth=15,
        random_state=42
    ),

    "Random Forest": RandomForestRegressor(
        n_estimators=100,
        max_depth=15,
        random_state=42,
        n_jobs=-1
    )
}

# 3. Train and save each model
for name, model in models.items():

    print("\nTraining:", name)

    model.fit(X_train, y_train)

    filename = name.lower().replace(" ", "_") + ".pkl"
    model_path = MODEL_DIR / filename

    joblib.dump(model, model_path)

    print(name, "training completed!")
    print("Model saved at:", model_path)

print("\nALL MODELS TRAINED SUCCESSFULLY!")
