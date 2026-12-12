
# Employee Attrition Prediction System

A Machine Learning-based application designed to predict whether an employee is likely to leave an organization or continue working. This project uses employee-related information to identify patterns associated with employee attrition and builds classification models to make predictions.

The project follows an end-to-end Machine Learning workflow, including data understanding, exploratory data analysis, preprocessing, feature engineering, model development, model evaluation, hyperparameter tuning, and deployment.

The final trained Machine Learning pipeline is integrated into an interactive **Streamlit Web Application**, allowing users to enter employee details and receive attrition predictions.

---

## 🚀 Project Overview

Employee attrition refers to employees leaving an organization for various reasons, such as job dissatisfaction, compensation, workload, limited career growth, and work-life balance.

High employee attrition can lead to recruitment costs, loss of experienced employees, reduced productivity, and additional training expenses.

The objective of this project is to use Machine Learning techniques to analyze employee data and predict the likelihood of employee attrition.

### 🎯 Project Objectives

- Understand and analyze employee-related data.
- Perform Exploratory Data Analysis (EDA) to identify patterns and relationships.
- Handle missing values and prepare categorical features for Machine Learning.
- Apply feature engineering to create meaningful features.
- Build and compare multiple classification algorithms.
- Evaluate model performance using appropriate evaluation metrics.
- Apply hyperparameter tuning to improve model generalization.
- Deploy the final trained model using Streamlit.

---

## ✨ Key Features

### 1. Data Understanding and Exploratory Data Analysis

- Loaded and analyzed the employee dataset using Pandas.
- Examined dataset dimensions, column names, data types, and statistical summaries.
- Identified numerical and categorical features.
- Analyzed the target variable to understand employee attrition distribution.
- Used visualizations to explore employee characteristics and their relationship with attrition.
- Identified patterns and trends that could influence employee attrition.

### 2. Data Preprocessing

- Checked the dataset for missing values and data inconsistencies.
- Separated input features and the target variable.
- Identified ordinal and nominal categorical variables.
- Applied **Ordinal Encoding** to convert ordered categorical features into numerical values.
- Applied **One-Hot Encoding** to convert nominal categorical features into numerical representations.
- Prepared the dataset for Machine Learning model development.

### 3. Feature Engineering

Created additional features using existing employee attributes to provide potentially useful information to the models.

**Features created:**

- **Promotions per Year:** Calculated using the number of promotions divided by years at the company.
- **Income per Company Year:** Calculated using monthly income divided by years at the company.

These features were introduced to help the models explore additional relationships between employee characteristics and attrition.

### 4. Machine Learning Model Development

Implemented and compared five classification algorithms:

| Model | Description |
|---|---|
| Logistic Regression | Linear classification algorithm used as a baseline model. |
| Decision Tree | Tree-based model that makes predictions using decision rules. |
| Random Forest | Ensemble algorithm that combines multiple decision trees. |
| Linear SVM | Classification algorithm that identifies an optimal decision boundary. |
| Gaussian Naive Bayes | Probability-based classifier using Bayes' theorem. |

### 5. Model Evaluation

Evaluated the implemented models using the following performance metrics:

- **Accuracy:** Measures the overall percentage of correct predictions.
- **Precision:** Measures how many predicted attrition cases were actually attrition cases.
- **Recall:** Measures how many actual attrition cases were correctly identified.
- **F1-Score:** Provides a balance between Precision and Recall.
- **Confusion Matrix:** Shows correct and incorrect classifications.
- **Training and Testing Accuracy:** Helps identify potential overfitting.

### 6. Hyperparameter Tuning

- Selected Random Forest for further tuning based on its initial testing performance.
- Applied **GridSearchCV** to search for suitable hyperparameter combinations.
- Used cross-validation to evaluate parameter combinations.
- Used F1-score as the scoring metric during tuning.
- Adjusted model parameters to control overfitting and improve generalization.

### 7. Model Deployment

- Saved the final trained Machine Learning pipeline using **Joblib**.
- Developed an interactive web application using **Streamlit**.
- Loaded the saved pipeline into the application.
- Designed input fields to collect employee-related information.
- Connected user inputs to the trained pipeline for prediction.
- Displayed the prediction result as **Likely to Leave** or **Likely to Stay**.

---

## 📊 Dataset Information

The project uses an employee dataset containing information about employee demographics, job characteristics, compensation, satisfaction, and workplace-related factors.

- **Dataset Size:** 59,598 rows and 23 columns.
- **Input Features:** 22.
- **Target Variable:** Attrition (1 column).
- **Problem Type:** Binary Classification.
- **Prediction Classes:** Leave and Stay.

### Feature Categories

**Numerical Features:**

- Age
- Years at Company
- Monthly Income
- Number of Promotions
- Distance from Home
- Number of Dependents
- Company Tenure

**Nominal Categorical Features:**

- Gender
- Job Role
- Overtime
- Marital Status
- Remote Work
- Leadership Opportunities
- Innovation Opportunities

**Ordinal Categorical Features:**

Ordered categorical variables, such as satisfaction, work-life balance, education level, and other ranked employee attributes, were encoded using Ordinal Encoding.

---

## 🛠️ Technologies & Libraries Used

| Technology / Library | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical computations |
| Matplotlib | Data visualization |
| Seaborn | Statistical data visualization |
| Scikit-learn | Preprocessing, model building, evaluation, and tuning |
| Joblib | Saving and loading the trained pipeline |
| Streamlit | Building the interactive web application |

---

## 📂 Project Structure

```text
Employee_Attrition_Project/
│
├── app.py
│   # Streamlit Web Application
│
├── predict.py
│   # Preprocessing,Prediction functions also function of employee_attrition_pipeline.joblib
│   # Which has Trained Model,Learned Encoders, Encoding Categorical columns and 'X' which contains names of features
│
├── employee_attrition_pipeline.joblib
│   # Saved Machine Learning Pipeline
│
├── requirements.txt
│   # Required Python Libraries
│
└── README.md
    # Project Documentation
```

---

## ⚙️ Installation & Setup Instructions

Follow the steps below to download, install, and run the application on your local machine.

### Step 1: Clone the Repository

Open your terminal and clone the project repository:

```bash
git clone <your-github-repository-url>
```

Navigate to the project directory:

```bash
cd Employee_Attrition_Project
```

### Step 2: Install Dependencies

Install the required Python libraries using the requirements file:

```bash
pip install -r requirements.txt
```

### Step 3: Run the Streamlit Application

Execute the following command in the project directory:

```bash
streamlit run app.py
```

### Step 4: Access the Application

After running the command, Streamlit will provide a local application URL.

Open the URL in your web browser to access the Employee Attrition Prediction System.

### Step 5: Generate Predictions

1. Enter the required employee details in the application.
2. Submit the entered information.
3. The application processes the input using the saved Machine Learning pipeline.
4. View the predicted employee attrition result.

---

## 🔄 Machine Learning Workflow

The project follows a systematic end-to-end Machine Learning process.

```text
Raw Employee Dataset
        |
        v
Data Understanding
        |
        v
Exploratory Data Analysis (EDA)
        |
        v
Data Preprocessing
        |
        v
Categorical Encoding
        |
        v
Feature Engineering
        |
        v
Train-Test Split
        |
        v
Model Building
        |
        v
Model Performance Comparison
        |
        v
Hyperparameter Tuning
        |
        v
Final Trained Pipeline
        |
        v
Model Saving using Joblib
        |
        v
Streamlit Deployment
        |
        v
Employee Details Input
        |
        v
Attrition Prediction
        |
        v
Likely to Leave / Likely to Stay
```

---

## 📈 Model Performance and Selection

Five classification algorithms were implemented and evaluated to identify a suitable model for employee attrition prediction.

The initial model comparison showed that Random Forest achieved the highest reported testing accuracy and F1-score among the five models for which results were available.

Therefore, Random Forest was selected for further hyperparameter tuning.

The tuning process focused on improving generalization and reducing overfitting.

**Evaluation metrics considered:**

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix
- Training vs Testing Performance

---

## 🌐 Application Workflow

The deployed application follows a simple prediction process:

```text
User
  |
  v
Streamlit Web Interface
  |
  v
Enter Employee Details
  |
  v
Load Saved ML Pipeline
  |
  v
Preprocessing and Prediction
  |
  v
Display Prediction Result
  |
  v
Likely to Leave / Likely to Stay
```

---

## 🎯 Project Outcome

Successfully developed an end-to-end Employee Attrition Prediction System using Machine Learning.

The project demonstrates the practical application of data analysis, feature engineering, classification algorithms, model evaluation, hyperparameter tuning, and web application deployment.

The Streamlit application provides a user-friendly interface for generating employee attrition predictions using the saved Machine Learning pipeline.

---

## 🔮 Future Improvements

- **Improve Prediction Performance:** Explore additional algorithms and tuning techniques to improve model performance.
- **Additional Employee Features:** Incorporate more relevant HR-related information to improve prediction quality.
- **Real-Time Integration:** Connect the application with organizational HR systems for real-time predictions.
- **Model Monitoring:** Monitor prediction performance and retrain the model when necessary.
- **Interactive Analytics Dashboard:** Add visual reports to help HR teams understand attrition patterns.
- **Explainable AI:** Provide insights into the factors influencing model predictions.

---

## 📌 Conclusion

This project demonstrates how Machine Learning can be applied to employee data to predict potential attrition.

By following a complete Machine Learning workflow, from data preprocessing and model development to hyperparameter tuning and deployment, the project provides a practical example of building and deploying a predictive application.

The developed system can support organizations in understanding attrition patterns and making more informed employee retention decisions.

---


**Developed using Python, Scikit-learn, and Streamlit.**
