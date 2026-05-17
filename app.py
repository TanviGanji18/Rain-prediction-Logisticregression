import streamlit as st
import joblib
import numpy as np

# Load model and scaler

model = joblib.load("model.pkl")
scaler = joblib.load("scaler.pkl")

st.title("Rain Prediction System")

st.write(
"Predict whether it will rain tomorrow"
)

# Inputs

mintemp = st.number_input(
"Minimum Temperature"
)

maxtemp = st.number_input(
"Maximum Temperature"
)

rainfall = st.number_input(
"Rainfall"
)

humidity9 = st.slider(
"Humidity 9AM",
0,
100
)

humidity3 = st.slider(
"Humidity 3PM",
0,
100
)

pressure9 = st.number_input(
"Pressure 9AM"
)

pressure3 = st.number_input(
"Pressure 3PM"
)

wind9 = st.number_input(
"Wind Speed 9AM"
)

wind3 = st.number_input(
"Wind Speed 3PM"
)

raintoday = st.selectbox(
"Rain Today",
["No","Yes"]
)

if raintoday=="Yes":
    raintoday=1
else:
    raintoday=0


if st.button("Predict"):

    data=np.array([[
        mintemp,
        maxtemp,
        rainfall,
        humidity9,
        humidity3,
        pressure9,
        pressure3,
        wind9,
        wind3,
        raintoday
    ]])

    data=scaler.transform(data)

    prediction=model.predict(data)

    if prediction[0]==1:

        st.success(
        "Rain expected tomorrow"
        )

    else:

        st.error(
        "No rain tomorrow"
        )