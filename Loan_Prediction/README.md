# Loan Approval Prediction System

## 🏦 Overview

A Machine Learning based Loan Approval Prediction System built using Python, Scikit-learn, and Streamlit. This project predicts whether a loan application is likely to be approved based on applicant details such as income, education, employment status, credit history, and property area.

The project demonstrates the complete end-to-end Machine Learning workflow including:

* Data Cleaning & Preprocessing
* Feature Engineering
* Pipeline Building
* Model Training
* Model Serialization
* Streamlit Web App Deployment
* Probability-Based Prediction

---

# 🚀 Features

✅ Interactive Streamlit Web Application
✅ Real-time Loan Approval Prediction
✅ Feature Engineering using Income Ratios
✅ Machine Learning Pipeline using Scikit-learn
✅ Categorical Encoding & Missing Value Handling
✅ Probability-Based Output
✅ Clean UI for User Inputs

---

# 🛠️ Tech Stack

| Technology           | Usage                |
| -------------------- | -------------------- |
| Python               | Core Programming     |
| Pandas               | Data Analysis        |
| NumPy                | Numerical Operations |
| Scikit-learn         | ML Model & Pipelines |
| Streamlit            | Web Application      |
| Matplotlib & Seaborn | Data Visualization   |
| Pickle               | Model Serialization  |

---

# 📂 Project Structure

```bash
Loan_Prediction/
│
├── app.py                 # Streamlit Application
├── Dataset.csv            # Dataset
├── model.pkl              # Trained ML Model
├── Project.ipynb          # Model Training Notebook
├── Graphs.png             # Visualizations
├── Output.png             # Sample Output
└── README.md              # Project Documentation
```

---

# ⚙️ Machine Learning Workflow

## 1️⃣ Data Preprocessing

* Removed unnecessary columns
* Handled missing values using `SimpleImputer`
* Encoded categorical variables using `OneHotEncoder`
* Applied scaling using `MaxAbsScaler`
* Applied logarithmic transformation using `FunctionTransformer`

---

## 2️⃣ Feature Engineering

Created additional features such as:

* `Total_Income`
* `Loan_to_Income`

These engineered features help improve model understanding and prediction capability.

---

## 3️⃣ Model Building

The project uses:

* Logistic Regression

Integrated inside a Scikit-learn Pipeline for efficient preprocessing and prediction.

---

## 4️⃣ Web Application

A user-friendly Streamlit interface allows users to:

* Enter applicant details
* Predict loan approval probability
* View approval/rejection confidence instantly

---

# 📊 Sample Prediction

```python
Loan is likely to be approved with 84.53% probability.
```


---

# 📈 Future Improvements

* Add Multiple ML Models Comparison
* Deploy on Streamlit Cloud / Render / HuggingFace
* Add Model Accuracy Dashboard
* Improve UI Design
* Add Explainable AI (SHAP)
* Add User Authentication
* Integrate SQL Database

---

# 🎯 Why This Project Matters

This project demonstrates practical understanding of:

* Machine Learning Pipelines
* Real-world Prediction Systems
* Data Preprocessing
* Feature Engineering
* Model Deployment
* End-to-End Data Science Workflow

It is a strong beginner-to-intermediate level project for aspiring:

* Data Scientists
* Data Analysts
* Machine Learning Engineers

---

# 👨‍💻 Author

Prasoon Kumar

Aspiring Data Scientist passionate about Machine Learning, Data Analytics, and building real-world AI solutions.

---

# ⭐ If You Like This Project

Give this repository a ⭐ on GitHub and connect with me for collaboration and learning opportunities.
