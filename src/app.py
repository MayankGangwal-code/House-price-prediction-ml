import streamlit as st
import joblib
import numpy as np

# Load model
model = joblib.load("model/house_price_model.pkl")

st.title("🏠 House Price Prediction")

st.write("Enter house details below:")

# Inputs (same features used in training)
overall_qual = st.number_input("Overall Quality", min_value=1, max_value=10, value=5)
gr_liv_area = st.number_input("Living Area (sq ft)", min_value=0, value=1500)
garage_cars = st.number_input("Garage Cars", min_value=0, value=1)
total_bsmt_sf = st.number_input("Basement Area", min_value=0, value=800)
year_built = st.number_input("Year Built", min_value=1800, max_value=2025, value=2000)
full_bath = st.number_input("Full Bathrooms", min_value=0, value=2)
tot_rms = st.number_input("Total Rooms Above Ground", min_value=0, value=6)
garage_area = st.number_input("Garage Area", min_value=0, value=400)
lot_area = st.number_input("Lot Area", min_value=0, value=8000)

# Predict button
if st.button("Predict Price"):

    features = np.array([[overall_qual,
                          gr_liv_area,
                          garage_cars,
                          total_bsmt_sf,
                          year_built,
                          full_bath,
                          tot_rms,
                          garage_area,
                          lot_area]])

    prediction = model.predict(features)

    st.success(f"Estimated House Price: ${prediction[0]:,.2f}")