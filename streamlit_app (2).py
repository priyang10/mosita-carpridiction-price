import joblib
import pandas as pd
import streamlit as st

model = joblib.load('model.pkl')

st.title('Car Price Prediction')

present_price = st.number_input('Present Price (lakhs)', min_value=0.0, value=5.0)
kms = st.number_input('Kms Driven', min_value=0, value=30000)
age = st.number_input('Car Age (years)', min_value=0, value=5)
owner = st.selectbox('Owner', [0, 1, 2, 3])
fuel = st.selectbox('Fuel Type', ['Petrol', 'Diesel', 'CNG'])
seller = st.selectbox('Seller Type', ['Dealer', 'Individual'])
trans = st.selectbox('Transmission', ['Manual', 'Automatic'])

if st.button('Predict'):
    data = pd.DataFrame([{
        'Present_Price': present_price, 'Kms_Driven': kms, 'Fuel_Type': fuel,
        'Seller_Type': seller, 'Transmission': trans, 'Owner': owner, 'Car_Age': age,
    }])
    st.success(f'Predicted Selling Price: {model.predict(data)[0]:.2f} lakhs')
