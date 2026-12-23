
import numpy as np
import matplotlib
from pathlib import Path
import joblib

# Use non-GUI backend
matplotlib.use("Agg")

import matplotlib.pyplot as plt
from sklearn.metrics import r2_score

# Main project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Folder paths
RESULT_DIR = BASE_DIR / "outputs" / "results"
MODEL_DIR = BASE_DIR / "models"
GRAPH_DIR = BASE_DIR / "outputs" / "graphs"

GRAPH_DIR.mkdir(parents=True, exist_ok=True)

# 1. Load testing data
data_path = RESULT_DIR / "processed_data.npz"
data = np.load(data_path)

X_test = data["X_test"]
y_test = data["y_test"]

# 2. Load Random Forest model
model_path = MODEL_DIR / "random_forest.pkl"
model = joblib.load(model_path)

# 3. Predict fertilizer rates
y_pred = model.predict(X_test)

# 4. Calculate R2 score
score = r2_score(y_test, y_pred)

print("Random Forest R2 Score:", score)

# 5. Create Actual vs Predicted graph
plt.figure(figsize=(8, 5))

plt.scatter(y_test, y_pred, alpha=0.4)

plt.xlabel("Actual Fertilizer Rate (kg/ha)")
plt.ylabel("Predicted Fertilizer Rate (kg/ha)")
plt.title("Actual vs Predicted Fertilizer Rate")

# Reference line
minimum = min(y_test.min(), y_pred.min())
maximum = max(y_test.max(), y_pred.max())

plt.plot(
    [minimum, maximum],
    [minimum, maximum],
    linestyle="--"
)

plt.tight_layout()

# 6. Save graph inside outputs/graphs
graph_path = GRAPH_DIR / "actual_vs_predicted.png"
plt.savefig(graph_path, dpi=300)

plt.close()

print("Actual vs Predicted graph saved successfully!")
print("Saved at:", graph_path)
