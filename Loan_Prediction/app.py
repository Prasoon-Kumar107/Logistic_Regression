import streamlit as st
import pickle as p
import pandas as pd
st.title("Loan Approval Prediction")
model = p.load(open("model.pkl","rb"))
Gender = st.radio("What is your Gender?",["Male","Female"],horizontal=True)
Married = st.radio("Are you Married?:",["Yes","No"],horizontal=True)
Dependents = st.radio("Does family of client depend on him/her for expenses?",["0","1","2","3+"],horizontal=True)
Education = st.radio("What is your Qualifications?",["Graduate","Non-Graduate"],horizontal=True)
Self_Employed = st.radio("Are you self employed?",["Yes","No"],horizontal=True)
Loan_Amount_Term = st.slider("Enter the loan amount term",0,500,250)
Credit_History = st.radio("Do you have a credit history?",[0,1],horizontal=True)
Property_Area = st.radio("What is the area of your property?",['Urban', 'Rural', 'Semiurban'],horizontal=True)
ApplicantIncome = st.slider("What is your income?",100,100000,50000)
CoapplicantIncome = st.slider("What is coapplicant income",0,50000,25000)
LoanAmount = st.slider("What is the amount of loan?",0,1000,500)
Total_Income = ApplicantIncome + CoapplicantIncome
Loan_to_Income = LoanAmount / Total_Income
input_data = pd.DataFrame({
    'Gender': [Gender],
    'Married': [Married],
    'Dependents': [Dependents],
    'Education': [Education],
    'Self_Employed': [Self_Employed],
    'Loan_Amount_Term': [Loan_Amount_Term],
    'Credit_History': [Credit_History],
    'Property_Area': [Property_Area],
    'ApplicantIncome': [ApplicantIncome],
    'CoapplicantIncome': [CoapplicantIncome],
    'LoanAmount': [LoanAmount],
    'Loan_to_Income': [Loan_to_Income],
})
if st.button("Predict"):
    predict = model.predict_proba(input_data)
    reject_prob = float(predict[0][0] * 100)
    approve_prob = float(predict[0][1] * 100)
    if approve_prob >= 50:
        st.success(
            f"Loan is likely to be approved with {approve_prob:.2f}% probability."
        )
    else:
        st.error(
            f"Loan is not likely to be approved with {reject_prob:.2f}% confidence."
        )
else:
    st.info("Please enter client details and click Predict.")