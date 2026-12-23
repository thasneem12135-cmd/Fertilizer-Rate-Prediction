
import matplotlib
from pathlib import Path

# Use non-GUI backend
matplotlib.use("Agg")

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Locate main project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Load dataset
dataset_path = BASE_DIR / "Dataset" / "Fertilizer_Rate_Prediction (1).csv"
df = pd.read_csv(dataset_path)

# Select numerical columns
numerical_df = df.select_dtypes(include=["number"])

# Calculate correlation matrix
correlation_matrix = numerical_df.corr()

# Display correlation with target column
target = "Recommended_Fertilizer_Rate_kg_ha"

target_correlation = correlation_matrix[target].sort_values(
    ascending=False
)

print("\nCORRELATION WITH RECOMMENDED FERTILIZER RATE")
print(target_correlation)

# Plot correlation heatmap
plt.figure(figsize=(18, 14))

sns.heatmap(
    correlation_matrix,
    cmap="coolwarm",
    annot=False,
    linewidths=0.3
)

plt.title("Correlation Heatmap of Fertilizer Dataset")
plt.tight_layout()

# Save heatmap in outputs/graphs
graph_path = BASE_DIR / "outputs" / "graphs" / "correlation_heatmap.png"
plt.savefig(graph_path, dpi=300)

plt.close()

print("\nCorrelation analysis completed successfully!")
print("Correlation heatmap saved successfully!")
print("Saved at:", graph_path)
