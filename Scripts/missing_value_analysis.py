
import pandas as pd
import numpy as np
import matplotlib
from pathlib import Path

# Use non-GUI backend
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import seaborn as sns

# Locate main project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# 1. Load the dataset
dataset_path = BASE_DIR / "Dataset" / "Fertilizer_Rate_Prediction (1).csv"
df = pd.read_csv(dataset_path)

# 2. Display missing value count and percentage
missing_count = df.isnull().sum()
missing_percentage = (missing_count / len(df)) * 100

# 3. Create missing value summary table
missing_data = pd.DataFrame({
    "Missing Count": missing_count,
    "Missing Percentage": missing_percentage
})

# 4. Display only columns containing missing values
missing_data = missing_data[missing_data["Missing Count"] > 0]

missing_data = missing_data.sort_values(
    by="Missing Count",
    ascending=False
)

print("\nMISSING VALUE ANALYSIS")
print(missing_data)

# 5. Display total missing values
print("\nTotal Missing Values:", df.isnull().sum().sum())

# 6. Check missing values in target column
target = "Recommended_Fertilizer_Rate_kg_ha"

print(
    "\nMissing Values in Target Column:",
    df[target].isnull().sum()
)

# 7. Visualize missing values
plt.figure(figsize=(12, 8))

sns.barplot(
    x="Missing Count",
    y=missing_data.index,
    data=missing_data
)

plt.title("Missing Values in Each Column")
plt.xlabel("Number of Missing Values")
plt.ylabel("Column Names")

plt.tight_layout()

# 8. Save the chart in outputs/graphs
graph_path = BASE_DIR / "outputs" / "graphs" / "missing_values_chart.png"
plt.savefig(graph_path, dpi=300)

plt.close()

print("\nMissing value chart saved successfully!")
print("Saved at:", graph_path)
