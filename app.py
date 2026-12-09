import streamlit as st
import numpy as np
import joblib
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Input, Dense

# Rebuild the same network from the notebook
model = Sequential([
    Input(shape=(8,)),
    Dense(16, activation="relu"),
    Dense(12, activation="relu"),
    Dense(1, activation="sigmoid"),
])

# Load the trained weights from the existing model file
model.load_weights("diabetes_model.h5")
scaler = joblib.load("scaler.pkl")

# Streamlit UI
st.title("Pima Indian Diabetes Prediction")
st.write("Enter the following health details:")

preg = st.number_input("Pregnancies", min_value=0.0)
glucose = st.number_input("Glucose", min_value=0.0)
bp = st.number_input("BloodPressure", min_value=0.0)
skin = st.number_input("SkinThickness", min_value=0.0)
insulin = st.number_input("Insulin", min_value=0.0)
bmi = st.number_input("BMI", min_value=0.0)
dpf = st.number_input("DiabetesPedigreeFunction", min_value=0.0)
age = st.number_input("Age", min_value=0.0)

if st.button("Predict"):
    input_data = np.array([[preg, glucose, bp, skin, insulin, bmi, dpf, age]])
    input_scaled = scaler.transform(input_data)
    prediction = model.predict(input_scaled)[0][0]

    if prediction > 0.5:
        st.error(f"High chance of diabetes (Probability: {prediction:.2f})")
    else:
        st.success(f"Low chance of diabetes (Probability: {prediction:.2f})")