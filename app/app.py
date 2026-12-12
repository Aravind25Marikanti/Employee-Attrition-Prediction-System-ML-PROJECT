import streamlit as st

import sys
sys.path.append('src')

import pandas as pd
from predict import predict_attrition

st.title("Employee Attrition Prediction")

st.write(
    "Enter employee details to predict whether the employee "
    "is likely to stay or leave the company."
)

st.header("Employee Details")

# Numerical Inputs
age = st.number_input("Age", min_value=18, max_value=100, value=30)

years = st.number_input("Years at Company", min_value=0, value=5)

income = st.number_input("Monthly Income", min_value=0, value=5000)

promotions = st.number_input("Number of Promotions", min_value=0, value=1)

distance = st.number_input("Distance from Home", min_value=0, value=10)

dependents = st.number_input("Number of Dependents", min_value=0, value=1)

tenure = st.number_input("Company Tenure", min_value=0, value=5)

# Nominal Inputs
gender = st.selectbox("Gender", ["Female", "Male"])

job_role = st.selectbox(
    "Job Role",
    ["Education", "Finance", "Healthcare", "Media", "Technology"]
)

overtime = st.selectbox("Overtime", ["No", "Yes"])

marital_status = st.selectbox(
    "Marital Status",
    ["Divorced", "Married", "Single"]
)

remote_work = st.selectbox("Remote Work", ["No", "Yes"])

leadership = st.selectbox(
    "Leadership Opportunities", ["No", "Yes"]
)

innovation = st.selectbox(
    "Innovation Opportunities", ["No", "Yes"]
)


# Ordinal Inputs
work_life = st.selectbox(
    "Work-Life Balance", ["Poor", "Fair", "Good", "Excellent"]
)

satisfaction = st.selectbox(
    "Job Satisfaction", ["Low", "Medium", "High", "Very High"]
)

performance = st.selectbox(
    "Performance Rating",
    ["Low", "Below Average", "Average", "High"]
)

education = st.selectbox(
    "Education Level",
    ["High School", "Associate Degree", "Bachelor’s Degree",
     "Master’s Degree", "PhD"]
)

job_level = st.selectbox(
    "Job Level", ["Entry", "Mid", "Senior"]
)

company_size = st.selectbox(
    "Company Size", ["Small", "Medium", "Large"]
)

company_reputation = st.selectbox(
    "Company Reputation", ["Poor", "Fair", "Good", "Excellent"]
)

recognition = st.selectbox(
    "Employee Recognition", ["Low", "Medium", "High", "Very High"]
)


input_data = pd.DataFrame([{
    'Age': age,
    'Gender': gender,
    'Years at Company': years,
    'Job Role': job_role,
    'Monthly Income': income,
    'Work-Life Balance': work_life,
    'Job Satisfaction': satisfaction,
    'Performance Rating': performance,
    'Number of Promotions': promotions,
    'Overtime': overtime,
    'Distance from Home': distance,
    'Education Level': education,
    'Marital Status': marital_status,
    'Number of Dependents': dependents,
    'Job Level': job_level,
    'Company Size': company_size,
    'Company Tenure': tenure,
    'Remote Work': remote_work,
    'Leadership Opportunities': leadership,
    'Innovation Opportunities': innovation,
    'Company Reputation': company_reputation,
    'Employee Recognition': recognition
}])

if st.button("Predict Attrition"):

    result = predict_attrition(input_data)

    if result == "Left":
        st.error("Prediction: Employee is likely to LEAVE.")
    else:
        st.success("Prediction: Employee is likely to STAY.")
