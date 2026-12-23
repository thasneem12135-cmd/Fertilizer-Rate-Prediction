
import pandas as pd

# Load dataset
df = pd.read_csv("Dataset/Fertilizer_Rate_Prediction (1).csv")

print("\nALL DATASET COLUMNS")
print("===================")

for i, column in enumerate(df.columns, start=1):
    print(i, "-", column)

print("\nTotal Columns:", len(df.columns))
