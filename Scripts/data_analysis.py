
# STEP 1: Import required libraries

import pandas as pd
import numpy as np
from pathlib import Path

# STEP 2: Locate the main project folder

BASE_DIR = Path(__file__).resolve().parent.parent

# STEP 3: Load the fertilizer dataset

dataset_path = BASE_DIR / "Dataset" / "Fertilizer_Rate_Prediction (1).csv"
df = pd.read_csv(dataset_path)

# STEP 4: Display first five rows

print("\nFIRST FIVE ROWS")
print(df.head())

# STEP 5: Display dataset shape

print("\nDATASET SHAPE")
print(df.shape)

# STEP 6: Display column names

print("\nCOLUMN NAMES")
print(df.columns.tolist())

# STEP 7: Display dataset information

print("\nDATASET INFORMATION")
df.info()

# STEP 8: Display statistical summary

print("\nSTATISTICAL SUMMARY")
print(df.describe())

# STEP 9: Check missing values

print("\nMISSING VALUES")
print(df.isnull().sum().sum())

# STEP 10: Check duplicate records

print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())
