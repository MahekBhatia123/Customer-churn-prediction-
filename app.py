import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("model.pkl")

st.title("Customer Churn Prediction")
st.write("Enter customer details")

# ===== Inputs matching training data =====
age = st.number_input("Age", min_value=18, max_value=100)
tenure = st.number_input("Tenure (years)", min_value=0, max_value=10)
balance = st.number_input("Account Balance", min_value=5000,step=1000)
is_active = st.selectbox("Is Active Member?", [0, 1])
salary = st.number_input("Estimated Salary", min_value=10000,step=1000)
gender = st.selectbox("Gender", ["Male", "Female"])
num_products = st.selectbox("Number of Products", [1, 2, 3, 4])
has_card = st.selectbox("Has Credit Card?", [0, 1])


# Convert gender to Gender_Male
gender_male = 1 if gender == "Male" else 0

if st.button("Predict"):
    # Create DataFrame EXACTLY like training data
    df = pd.DataFrame([{
        "Age": age,
        "Tenure": tenure,
        "Balance": balance,
        "IsActiveMember": is_active,
        "EstimatedSalary": salary,
        "Gender_Male": gender_male,
        "NumOfProducts": num_products,
        "HasCrCard": has_card
    }])

    # Prediction
    prob = model.predict_proba(df)[0][1]

    st.subheader("Result")

    if prob > 0.5:
        st.error("Prediction: Customer will CHURN ")
    else:
        st.success("Prediction: Customer will not CHURN ")

   

