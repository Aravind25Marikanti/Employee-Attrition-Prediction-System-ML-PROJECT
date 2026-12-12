# Employee Attrition Prediction System

## 1. Project Overview
This project uses Machine Learning to predict whether an employee is likely to leave or stay in a company.

## 2. Problem Statement
Employee attrition can affect company productivity and increase recruitment costs. This project aims to identify employees who may leave using employee-related information.

## 3. Dataset
- Dataset: Employee Attrition Dataset
- Total Records: 59,598
- Original Features: 22 input features
- Target Variable: Attrition

## 4. Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib

## 5. Project Approach
1. Data loading and understanding
2. Exploratory Data Analysis (EDA)
3. Data cleaning and preprocessing
4. Encoding categorical variables
5. Feature engineering
6. Training and comparing multiple ML models
7. Hyperparameter tuning using GridSearchCV
8. Final model selection
9. Model serialization
10. Streamlit application development

## 6. Final Model
Random Forest Classifier with optimized hyperparameters using GridSearchCV.

## 7. Final Model Performance
- Precision: 74.31%
- Recall: 72.49%
- F1 Score: 73.39%
- Training Accuracy: 77.83%
- Testing Accuracy: 75.01%

## 8. Application
A Streamlit frontend allows users to enter employee details and receive an attrition prediction.

## 9. How to Run the Project
Install the required libraries:

`pip install -r requirements.txt`

Run the Streamlit application from the main project folder:

`streamlit run app/app.py`

## 10. Prediction Output
The application predicts one of two outcomes:
- Stayed
- Left

**Note:** Predictions are estimates from a machine learning model and are not guarantees about employee decisions.
