import streamlit as st
import requests

API_URL = "https://titanic-app-toet.onrender.com/predict"


st.set_page_config(page_title="Titanic Survival Predictor", page_icon="🚢")

st.title("🚢 Titanic Survival Prediction App")
st.write("Enter passenger details below to predict their survival chance.")

col1, col2 = st.columns(2)

with col1:
    pclass = st.selectbox("Ticket Class (Pclass)", [1, 2, 3], index=2, format_func=lambda x: f"Class {x}")
    sex = st.selectbox("Sex", ["male", "female"])
    age = st.number_input("Age", min_value=0.0, max_value=100.0, value=29.0, step=1.0)
    embarked = st.selectbox(
        "Port of Embarkation",
        ["S", "C", "Q"],
        format_func=lambda x: {"S": "Southampton (S)", "C": "Cherbourg (C)", "Q": "Queenstown (Q)"}[x]
    )

with col2:
    sibsp = st.number_input("Siblings / Spouses Aboard (SibSp)", min_value=0, max_value=10, value=0, step=1)
    parch = st.number_input("Parents / Children Aboard (Parch)", min_value=0, max_value=10, value=0, step=1)
    fare = st.number_input("Ticket Fare ($)", min_value=0.0, max_value=600.0, value=15.0, step=1.0)

if st.button("Predict Survival", type="primary", use_container_width=True):
    payload = {
        "Pclass": pclass,
        "Sex": sex,
        "Age": age,
        "SibSp": sibsp,
        "Parch": parch,
        "Fare": fare,
        "Cabin": None,
        "Embarked": embarked
    }

    with st.spinner("Contacting prediction API (may take ~40s if waking up)..."):
        try:
            response = requests.post(API_URL, json=payload, timeout=60)
            if response.status_code == 200:
                data = response.json()
                prob = data["survival_probability"] * 100
                if data["survived"] == 1:
                    st.success(f"**{data['result']}** — Survival Probability: **{prob:.1f}%**")
                else:
                    st.error(f"**{data['result']}** — Survival Probability: **{prob:.1f}%**")
            else:
                st.warning(f"API returned status code {response.status_code}: {response.text}")
        except Exception as e:
            st.error(f"Could not connect to the API: {e}")