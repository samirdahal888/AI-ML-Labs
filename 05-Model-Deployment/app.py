# Step 3: a simple page that sends the user's input to the API
import os

import requests
import streamlit as st

# On Streamlit Cloud we set API_URL in Secrets. On our laptop it uses the local API.
API_URL = os.getenv("API_URL", "http://127.0.0.1:8000/predict")

st.title("Would you survive the Titanic?")

pclass = st.selectbox("Ticket class", [1, 2, 3])
sex = st.radio("Sex", ["male", "female"])
age = st.slider("Age", 1, 80, 22)

if st.button("Predict"):
    data = {"Pclass": pclass, "Sex": 1 if sex == "female" else 0, "Age": age}
    result = requests.post(API_URL, json=data).json()

    if result["survived"]:
        st.success(f"You survived! Chance: {result['chance']:.0%}")
    else:
        st.error(f"You did not survive. Chance: {result['chance']:.0%}")
