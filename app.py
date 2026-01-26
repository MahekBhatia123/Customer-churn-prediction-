import streamlit as st
import pandas as pd
import joblib

# Load model
model = joblib.load("model.pkl")

st.title("Customer Churn Prediction")
st.write("Enter customer details")

# Inputs
gender = st.selectbox("Gender", ["Male", "Female"])
tenure = st.number_input("Tenure (months)", 0, 72)
monthly = st.number_input("Monthly Charges", min_value=0.0)
total = st.number_input("Total Charges", min_value=0.0)

if st.button("Predict"):
    # Create DataFrame
    df = pd.DataFrame([[gender, tenure, monthly, total]],
        columns=["gender", "tenure", "monthly_charges", "total_charges"]
    )

    # Encode categorical
    df["gender"] = df["gender"].map({"Male": 1, "Female": 0})

    # Predict probability
    prob = model.predict_proba(df)[0][1]  # probability of churn

    st.subheader("Result")

    if prob > 0.5:
        st.error("Prediction: Customer will CHURN ❌")
    else:
        st.success("Prediction: Customer will NOT churn ✅")

    st.write("Churn Probability:", round(prob, 2))
