
import pandas as pd
import matplotlib
from pathlib import Path

# Use a non-GUI backend
matplotlib.use("Agg")

import matplotlib.pyplot as plt

# Locate main project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Define folder paths
RESULT_DIR = BASE_DIR / "outputs" / "results"
GRAPH_DIR = BASE_DIR / "outputs" / "graphs"

GRAPH_DIR.mkdir(parents=True, exist_ok=True)

# 1. Load evaluation results
results_path = RESULT_DIR / "model_evaluation_results.csv"
df = pd.read_csv(results_path)

print("\nMODEL COMPARISON")
print(df.to_string(index=False))

# 2. Create bar chart
fig, ax = plt.subplots(figsize=(8, 5))

ax.bar(df["Model"], df["R2 Score"])

ax.set_title("Model Performance Comparison")
ax.set_xlabel("Machine Learning Models")
ax.set_ylabel("R2 Score")

ax.set_ylim(0, 1)
plt.xticks(rotation=15)

plt.tight_layout()

# 3. Save chart inside outputs/graphs
graph_path = GRAPH_DIR / "model_comparison.png"
plt.savefig(graph_path, dpi=300)

plt.close()

print("\nModel comparison chart saved successfully!")
print("Saved at:", graph_path)
