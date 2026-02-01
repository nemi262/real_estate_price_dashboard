import streamlit as st
import pandas as pd
from price_prediction import predict_price

# Load dataset
df = pd.read_csv("cleaned_real_estate.csv")

st.title("🏠 Real Estate Price Prediction Dashboard")

st.write("Estimate house prices based on city and area.")

# City selection
city = st.selectbox("Select City", sorted(df['city'].unique()))

# Area input
area = st.slider("Select Area (in sqft)", 500, 5000, 1000)

# Predict button
if st.button("Predict Price"):
    estimated_price = predict_price(city, area)
    st.success(f"Estimated House Price: ₹ {estimated_price:,.0f}")
