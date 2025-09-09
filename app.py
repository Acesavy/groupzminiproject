import streamlit as st
import joblib
import numpy as np
import pandas as pd

# Load saved model and encoders
model = joblib.load("price_model.pkl")
encoders = joblib.load("encoders.pkl")
model_columns = joblib.load("columns.pkl")

st.title("Laptop Price Predictor")
st.write("Choose the specification of your choice and get its predicted value")

# --- User inputs ---
def select_with_placeholder(label, options):
    options_with_placeholder = ["Select a value..."] + list(options)
    choice = st.selectbox(label, options_with_placeholder)
    if choice == "Select a value...":
        return None
    return choice

company = select_with_placeholder("Company", encoders['company'].classes_)
product = select_with_placeholder("Product", encoders['product'].classes_)
typename = select_with_placeholder("Type", encoders['typename'].classes_)
cpu = select_with_placeholder("CPU", encoders['cpu'].classes_)
ram = st.number_input("RAM (GB)", min_value=2, max_value=64, step=2)
memory = st.number_input("Memory (GB)", min_value=128, step=128)
gpu = encoders['gpu'].classes_[0]
opsys = select_with_placeholder("Operating System", encoders['opsys'].classes_)
screenresolution = select_with_placeholder("Screen Resolution", encoders['screenresolution'].classes_)
inches = st.slider("Screen Size (inches)", 10.0, 20.0, 15.6)
weight = st.number_input("Weight (kg)", min_value=0.8, max_value=5.0, value=2.0, step=0.1)
touchscreen = st.checkbox("Do you want a touchscreen feature?")


# --- Prediction ---
if st.button("Predict Price"):
    if None in [company, product, typename, cpu, opsys, screenresolution]:
        st.warning("Please select all required options before predicting.")
    else:
        input_data = pd.DataFrame({
            'laptop_id': 0,
            'company': [encoders['company'].transform([company])[0]],
            'product': [encoders['product'].transform([product])[0]],
            'typename': [encoders['typename'].transform([typename])[0]],
            'inches': [inches],
            'screenresolution': [encoders['screenresolution'].transform([screenresolution])[0]],
            'cpu': [encoders['cpu'].transform([cpu])[0]],
            'ram': [ram],
            'memory': [memory],
            'gpu': [encoders['gpu'].transform([gpu])[0]],
            'opsys': [encoders['opsys'].transform([opsys])[0]],
            'weight': [weight],
        })
        prediction = model.predict(input_data)[0]
        st.success(f"Predicted Laptop Price: €{prediction:.2f}")
        st.write("Prices displayed are as a result gotten from a trained Machine Learning model and may not be 100% acurrate")
