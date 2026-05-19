import streamlit as st
import pickle as p
st.title("Customer Churn Prediction")
model = p.load(open("model.pkl","rb"))
SeniorCitizen = st.radio("Is Customer a Senior Citizen?",[1,0],horizontal=True)
Partner = st.radio("Is Customer Married?:",["Yes","No"],horizontal=True)
Dependents = st.radio("Does family of customer depend on him/her for expenses?",["Yes","No"],horizontal=True)
tenure = st.slider("Tenure",0,80,40)
MultipleLines = st.radio("Does Customer have Multiple Services?",['Yes','No phone service', 'No'],horizontal=True)
InternetService = st.radio("Does Customer have Internet Service and it's type?",['DSL', 'Fiber optic', 'No'],horizontal=True)
OnlineSecurity = st.radio("Does Customer have secure Internet Connection?",['Yes','No','No internet service'],horizontal=True)
TechSupport = st.radio("Does Customer have any kind of techsupport?",['Yes','No','No internet service'],horizontal=True)
StreamingMovies = st.radio("Does Customer stream movies?",['Yes','No','No internet service'],horizontal=True)
Contract = st.radio("What type of contract does customer have?",['Month-to-month', 'One year', 'Two year'],horizontal=True)
PaperlessBilling = st.radio("Does customer use paperless biling?",["Yes","No"],horizontal=True)
PaymentMethod = st.radio("What payment method does customer use?",['Electronic check','Mailed check','Bank transfer (automatic)','Credit card (automatic)'],horizontal=True)
MonthlyCharges = st.slider("Monthly Charges are:",0,200,100)
TotalCharges = MonthlyCharges * tenure
import pandas as pd
input_data = pd.DataFrame({
    'SeniorCitizen': [SeniorCitizen],
    'Partner': [Partner],
    'Dependents': [Dependents],
    'tenure': [tenure],
    'MultipleLines': [MultipleLines],
    'InternetService': [InternetService],
    'OnlineSecurity': [OnlineSecurity],
    'TechSupport': [TechSupport],
    'StreamingMovies': [StreamingMovies],
    'Contract': [Contract],
    'PaperlessBilling': [PaperlessBilling],
    'PaymentMethod': [PaymentMethod],
    'MonthlyCharges': [MonthlyCharges],
    'TotalCharges': [TotalCharges]
})
predict = model.predict_proba(input_data)
if st.button("Predict"):
    value = float(predict[0][1]*100)
    if value >= 50:
        st.error(f"Customer is likely to churn with {value:.2f}% probability.")
    else:
        st.success(f"Customer is likely to stay with {100 - value:.2f}% confidence.")
else:
    st.info("Please enter customer details and click Predict.")
