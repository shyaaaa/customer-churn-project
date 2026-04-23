import streamlit as st   # type: ignore 
import pickle
import numpy as np
import os

# Load model
file_path = os.path.join(os.path.dirname(__file__), 'model.pkl')
model = pickle.load(open(file_path, 'rb'))

st.title("Customer Churn Prediction")

# Inputs (IMPORTANT: same order as training)
gender = st.selectbox("Gender (0=Female,1=Male)", [0,1])
SeniorCitizen = st.selectbox("Senior Citizen (0/1)", [0,1])
Partner = st.selectbox("Partner (0/1)", [0,1])
Dependents = st.selectbox("Dependents (0/1)", [0,1])
tenure = st.number_input("Tenure")
PhoneService = st.selectbox("Phone Service (0/1)", [0,1])
MultipleLines = st.selectbox("Multiple Lines (0/1/2)", [0,1,2])
InternetService = st.selectbox("Internet Service (0/1/2)", [0,1,2])
OnlineSecurity = st.selectbox("Online Security (0/1/2)", [0,1,2])
OnlineBackup = st.selectbox("Online Backup (0/1/2)", [0,1,2])
DeviceProtection = st.selectbox("Device Protection (0/1/2)", [0,1,2])
TechSupport = st.selectbox("Tech Support (0/1/2)", [0,1,2])
StreamingTV = st.selectbox("Streaming TV (0/1/2)", [0,1,2])
StreamingMovies = st.selectbox("Streaming Movies (0/1/2)", [0,1,2])
Contract = st.selectbox("Contract (0/1/2)", [0,1,2])
PaperlessBilling = st.selectbox("Paperless Billing (0/1)", [0,1])
PaymentMethod = st.selectbox("Payment Method (0/1/2/3)", [0,1,2,3])
MonthlyCharges = st.number_input("Monthly Charges")
TotalCharges = st.number_input("Total Charges")

if st.button("Predict"):
    input_data = np.array([[gender, SeniorCitizen, Partner, Dependents,
                            tenure, PhoneService, MultipleLines, InternetService,
                            OnlineSecurity, OnlineBackup, DeviceProtection,
                            TechSupport, StreamingTV, StreamingMovies,
                            Contract, PaperlessBilling, PaymentMethod,
                            MonthlyCharges, TotalCharges]])

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.write("Customer will churn ❌")
    else:
        st.write("Customer will stay ✅")