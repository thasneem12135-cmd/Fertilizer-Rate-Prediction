# Fertilizer Rate Prediction Using Machine Learning

## Project Overview
This project uses Machine Learning techniques to predict the recommended fertilizer application rate (kg/ha) based on agricultural and soil-related features.

The project includes data preprocessing, exploratory data analysis, feature engineering, feature selection, model comparison, hyperparameter tuning, final model evaluation, and fertilizer rate prediction.

## Machine Learning Models
- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor

## Best Model
**Tuned Random Forest Regressor**

Hyperparameters:
- n_estimators: 350
- max_depth: 40
- min_samples_split: 8
- min_samples_leaf: 2
- max_features: 0.9

## Final Model Performance

| Metric | Final Test Result |
|---|---:|
| MAE | 5.3050 kg/ha |
| RMSE | 6.7729 kg/ha |
| R² Score | 0.9626 |
| R² Percentage | 96.26% |

## Project Structure

```text
FERTILIZER RATE PREDICTION/
├── Advanced_Tuning/
├── Models/
├── Notebooks/
├── Outputs/
└── README.md
```

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Jupyter Notebook
- Joblib

## How to Run
1. Clone or download this repository.
2. Install the required Python libraries.
3. Open the project in VS Code or Jupyter Notebook.
4. Run the notebooks in the appropriate sequence.
5. Use `09_Final_Fertilizer_Prediction.ipynb` to test fertilizer rate predictions.

## Disclaimer
This project is an educational machine learning project. Its predictions should be validated using real-world field data and agronomic expertise before practical agricultural use.
