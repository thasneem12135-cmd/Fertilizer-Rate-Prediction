
import pandas as pd
import numpy as np
import joblib
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

# Locate main project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Create output folders if they do not exist
MODEL_DIR = BASE_DIR / "models"
RESULT_DIR = BASE_DIR / "outputs" / "results"

MODEL_DIR.mkdir(parents=True, exist_ok=True)
RESULT_DIR.mkdir(parents=True, exist_ok=True)

# 1. Load dataset
dataset_path = BASE_DIR / "Dataset" / "Fertilizer_Rate_Prediction (1).csv"
df = pd.read_csv(dataset_path)

print("Original Dataset Shape:", df.shape)

# 2. Define target
target = "Recommended_Fertilizer_Rate_kg_ha"

# 3. Columns to exclude
exclude_columns = [
    target,
    "Field_Application_Reference",
    "Recommendation_Date",
    "Fertilizer_Product_Type",
    "Fertilizer_Nutrient_Content_Percent",
    "Application_Method",
    "Application_Equipment_Type",
    "Equipment_Age_Years",
    "Equipment_Calibration_Index",
    "Application_Speed_km_h",
    "Working_Width_m",
    "Fertilizer_Flow_Rate_kg_min",
    "GPS_Accuracy_Index",
    "Variable_Rate_Application_Flag",
    "Fertilizer_Budget",
    "Fertilizer_Unit_Price"
]

# 4. Separate input and target
X = df.drop(columns=exclude_columns, errors="ignore")
y = df[target]

# 5. Identify numerical and categorical columns
numerical_columns = X.select_dtypes(include=np.number).columns
categorical_columns = X.select_dtypes(exclude=np.number).columns

print("\nNumerical Columns:", len(numerical_columns))
print("Categorical Columns:", len(categorical_columns))
print("Total Input Features:", X.shape[1])

# 6. Numerical preprocessing
numerical_pipeline = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

# 7. Categorical preprocessing
categorical_pipeline = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

# 8. Combine preprocessing
preprocessor = ColumnTransformer(transformers=[
    ("numerical", numerical_pipeline, numerical_columns),
    ("categorical", categorical_pipeline, categorical_columns)
])

# 9. Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

# 10. Fit on training data only
X_train_processed = preprocessor.fit_transform(X_train)
X_test_processed = preprocessor.transform(X_test)

# 11. Save preprocessing object inside models folder
preprocessor_path = MODEL_DIR / "preprocessor.pkl"
joblib.dump(preprocessor, preprocessor_path)

# 12. Save processed data inside outputs/results
processed_data_path = RESULT_DIR / "processed_data.npz"

np.savez_compressed(
    processed_data_path,
    X_train=X_train_processed.toarray()
        if hasattr(X_train_processed, "toarray")
        else X_train_processed,
    X_test=X_test_processed.toarray()
        if hasattr(X_test_processed, "toarray")
        else X_test_processed,
    y_train=y_train.to_numpy(),
    y_test=y_test.to_numpy()
)

print("\nUPDATED DATA PREPROCESSING COMPLETED!")
print("Training Data Shape:", X_train_processed.shape)
print("Testing Data Shape:", X_test_processed.shape)

print("\nSaved:", preprocessor_path)
print("Saved:", processed_data_path)

print("\nINPUT FEATURE NAMES:")
print(X.columns.tolist())
