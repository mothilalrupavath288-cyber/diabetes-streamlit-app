import streamlit as st
import pickle
import numpy as np

model = pickle.load(open("model.pkl", "rb"))

st.title("Diabetes Prediction App")

preg = st.number_input("Pregnancies")
glu = st.number_input("Glucose")
bp = st.number_input("Blood Pressure")
skin = st.number_input("Skin Thickness")
ins = st.number_input("Insulin")
bmi = st.number_input("BMI")
dpf = st.number_input("Diabetes Pedigree Function")
age = st.number_input("Age")

if st.button("Predict"):
    features = np.array([[preg, glu, bp, skin, ins, bmi, dpf, age]])
    result = model.predict(features)

    if result[0] == 1:
        st.error("Diabetic")
    else:
        st.success("Not Diabetic")