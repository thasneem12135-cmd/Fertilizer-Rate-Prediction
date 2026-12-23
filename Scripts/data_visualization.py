
import matplotlib
from pathlib import Path

# Use non-GUI backend
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# Locate main project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Load dataset
dataset_path = BASE_DIR / "Dataset" / "Fertilizer_Rate_Prediction (1).csv"
df = pd.read_csv(dataset_path)

# Graph output folder
GRAPH_DIR = BASE_DIR / "outputs" / "graphs"
GRAPH_DIR.mkdir(parents=True, exist_ok=True)

sns.set_style("whitegrid")


# 1. Distribution of Recommended Fertilizer Rate
plt.figure(figsize=(10, 5))

sns.histplot(
    df["Recommended_Fertilizer_Rate_kg_ha"],
    bins=30,
    kde=True
)

plt.title("Distribution of Recommended Fertilizer Rate")
plt.xlabel("Fertilizer Rate (kg/ha)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(GRAPH_DIR / "fertilizer_rate_distribution.png", dpi=300)
plt.close()


# 2. Boxplot of Recommended Fertilizer Rate
plt.figure(figsize=(10, 4))

sns.boxplot(
    x=df["Recommended_Fertilizer_Rate_kg_ha"]
)

plt.title("Boxplot of Recommended Fertilizer Rate")
plt.xlabel("Fertilizer Rate (kg/ha)")
plt.tight_layout()
plt.savefig(GRAPH_DIR / "fertilizer_rate_boxplot.png", dpi=300)
plt.close()


# 3. Distribution of Soil Nitrogen
plt.figure(figsize=(10, 5))

sns.histplot(
    df["Soil_Nitrogen_mg_kg"].dropna(),
    bins=30,
    kde=True
)

plt.title("Distribution of Soil Nitrogen")
plt.xlabel("Soil Nitrogen (mg/kg)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(GRAPH_DIR / "soil_nitrogen_distribution.png", dpi=300)
plt.close()


# 4. Relationship between Soil Nitrogen and Fertilizer Rate
plt.figure(figsize=(10, 5))

sns.scatterplot(
    data=df,
    x="Soil_Nitrogen_mg_kg",
    y="Recommended_Fertilizer_Rate_kg_ha",
    alpha=0.4
)

plt.title("Soil Nitrogen vs Recommended Fertilizer Rate")
plt.xlabel("Soil Nitrogen (mg/kg)")
plt.ylabel("Fertilizer Rate (kg/ha)")
plt.tight_layout()
plt.savefig(GRAPH_DIR / "nitrogen_vs_fertilizer_rate.png", dpi=300)
plt.close()


print("\nData visualization completed successfully!")
print("All four graphs saved successfully!")
print("Graph location:", GRAPH_DIR)
