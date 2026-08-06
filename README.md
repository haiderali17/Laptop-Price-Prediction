## Capstone Project – Laptop Price Prediction

In this project, I developed a complete end-to-end machine learning application to predict laptop prices based on hardware specifications. The project covers the entire machine learning lifecycle, from data preprocessing and feature engineering to model training, evaluation, and deployment using Streamlit.

### Steps Performed

- Loaded the Laptop Price dataset
- Performed Exploratory Data Analysis (EDA)
- Removed duplicate records
- Cleaned and transformed the dataset
- Created engineered features including:
  - CPU Brand
  - GPU Brand
  - Touchscreen
  - IPS Display
  - Screen Resolution
  - Pixels Per Inch (PPI)
  - SSD
  - HDD
- Built a preprocessing pipeline using:
  - OneHotEncoder
  - ColumnTransformer
- Split the dataset into training and testing sets
- Trained multiple regression models:
  - Linear Regression
  - Decision Tree Regressor
  - Random Forest Regressor
  - XGBoost Regressor
- Compared model performance using:
  - MAE
  - RMSE
  - R² Score
- Selected the best-performing model
- Saved the trained model using Joblib
- Built an interactive Streamlit web application
- Predicted laptop prices from user-selected specifications

### Concepts Covered

- Data Cleaning
- Exploratory Data Analysis
- Feature Engineering
- One-Hot Encoding
- ColumnTransformer
- Pipeline
- Regression
- Model Comparison
- Model Serialization
- Streamlit Deployment

### Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- XGBoost
- Joblib
- Streamlit

## Dataset used

- Laptop Price Dataset

### Live Demo

**Streamlit Application**
https://laptop-price-prediction-emfqnhwogiapppcxpapptigz.streamlit.app/

### Conclusion

This project demonstrates a complete end-to-end machine learning workflow, including data preprocessing, feature engineering, model development, evaluation, and deployment. It showcases how machine learning models can be transformed into interactive applications that allow users to estimate laptop prices based on real-world specifications.

## Author
**Haider Ali**

