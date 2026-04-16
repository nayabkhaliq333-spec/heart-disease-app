import streamlit as st
import pickle
import numpy as np

model = pickle.load(open('heart_model.pkl', 'rb'))

st.title("Heart Disease Prediction System")

age = st.number_input("Age")
sex = st.selectbox("Gender", ["Male", "Female"])
bp = st.number_input("Blood Pressure")
chol = st.number_input("Cholesterol")

sex = 1 if sex == "Male" else 0

if st.button("Predict"):
    data = np.array([[age, sex, bp, chol]])
    result = model.predict(data)

    if result[0] == 1:
        st.error("Heart Disease Detected")
    else:
        st.success("No Heart Disease")