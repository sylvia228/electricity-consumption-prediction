import streamlit as st
import joblib
import pandas as pd

model = joblib.load("model.pkl")

st.title("Household Electricity Consumption Prediction")

st.write("Enter the household details below to predict electricity consumption.")

temperature = st.number_input("House Temperature", value=25.0)
devices = st.number_input("Number of Devices", min_value=0, value=5)
hours = st.number_input("Machine Hours", min_value=0.0, value=5.0)
people = st.number_input("Number of People", min_value=0, value=3)

if st.button("Predict Consumption"):
    data = pd.DataFrame([[temperature, devices, hours, people]],
                        columns=["Temperature", "Devices", "Machine Hours", "People"])

    prediction = model.predict(data)

    st.success(f"Predicted Electricity Consumption: {prediction[0]:.2f} kWh")
