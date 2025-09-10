import streamlit as st
import joblib
import numpy as np

model = joblib.load("house_price_model.pkl")

st.title("House Price Prediction App")

st.divider()

st.write("This app uses machine learning for predicting house prices with given features of the house.  For using this app you can enter the inputs from this UI and then use predict button")

st.divider()

bedrooms = st.number_input("Number of Bedrooms", min_value=0, value = 0)
bathrooms = st.number_input("Number of Bathrooms", min_value=0, value = 0)
livingarea = st.number_input("Living Area", min_value=0, value = 2000)
condition = st.number_input("Condition",min_value=0, value = 3)
numberofschools = st.number_input("Number of Schools Nearby", min_value=0, value = 0)

st.divider()

X = [[bedrooms, bathrooms, livingarea, condition, numberofschools]]

predictbutton = st.button("Predict!")

if predictbutton:
    
    st.ballons()
    
    X_array = np.array(X)
    
    prediction = model.predict(X_array)
    
    st.write(f"Price prediction is {prediction}")
    
else:    
    st.write("Please use predict button after entering values")






#Order of X ['number of bedrooms', 'number of bathrooms', 'living area' ,  #'condition of the house', 'Number of schools nearby']