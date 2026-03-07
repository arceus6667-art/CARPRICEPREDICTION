import streamlit as st
import pandas as pd
import pickle

# Load model
model = pickle.load(open("car_price_model.pkl", "rb"))

st.title("🚗 Car Price Prediction App")

st.write("Enter car details to predict the selling price")

# User Inputs
year = st.number_input("Year", 2000, 2024)
km_driven = st.number_input("Kilometers Driven")

fuel = st.selectbox("Fuel Type", ["Petrol","Diesel","CNG","LPG"])

seller_type = st.selectbox(
    "Seller Type",
    ["Individual","Dealer","Trustmark Dealer"]
)

transmission = st.selectbox(
    "Transmission",
    ["Manual","Automatic"]
)

owner = st.selectbox(
    "Owner",
    ["First Owner","Second Owner","Third Owner","Fourth & Above Owner"]
)

mileage = st.number_input("Mileage")

engine = st.number_input("Engine")

max_power = st.number_input("Max Power")

seats = st.number_input("Seats",1,10)

brand = st.selectbox(
    "Brand",
    ["Maruti","Hyundai","Honda","Toyota","Ford","Mahindra","Tata"]
)

# Convert input to dataframe
input_data = pd.DataFrame({
    "year":[year],
    "km_driven":[km_driven],
    "fuel":[fuel],
    "seller_type":[seller_type],
    "transmission":[transmission],
    "owner":[owner],
    "mileage":[mileage],
    "engine":[engine],
    "max_power":[max_power],
    "seats":[seats],
    "brand":[brand]
})

# Prediction
if st.button("Predict Price"):

    prediction = model.predict(input_data)

    st.success(f"Estimated Car Price: ₹ {int(prediction[0]):,}")
