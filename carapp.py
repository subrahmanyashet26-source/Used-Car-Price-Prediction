import streamlit as st
import pandas as pd
import joblib

model = joblib.load(r"D:\UsedCarPricePrediction\CarApp\car_price_model.pk1")
st.title("🚗 Used Car Price Prediction")
st.write("Predict the resale price of your used car")
st.header("Enter Car Details")
brand = st.selectbox(
    "Select Car Brand",
    ["Maruti","subba", "Hyundai", "Honda", "Toyota", "Tata", "BMW"])
year = st.number_input(
    "Manufacturing Year", 1990, 2026, 2018)

fuel = st.selectbox(
    "Fuel Type",
    ["Petrol", "Diesel", "CNG", "LPG"])

km_driven = st.number_input(
    "Kilometres Driven", 0, 1000000, 50000)

transmission = st.selectbox(
    "Transmission",
    ["Manual", "Automatic"])

if st.button("Predict Price"):

    new_car = pd.DataFrame([{
        "brand": brand,
        "year": year,
        "fuel": fuel,
        "km_driven": km_driven,
        "transmission": transmission
    }])

    predicted_price = model.predict(new_car)[0]

    st.success("Prediction Successful!")

    st.subheader("Estimated Resale Price")

    st.write(f"### ₹ {predicted_price:,.2f}")
