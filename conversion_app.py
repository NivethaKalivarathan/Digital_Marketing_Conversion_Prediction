import streamlit as st
import numpy as np
import pandas as pd
import joblib

# Load trained model
model = joblib.load("best_model.joblib")
feature_names = joblib.load("feature_names.joblib")

st.title("Digital Marketing Conversion Prediction")

# Sidebar input
age = st.number_input("Age", min_value=18, max_value=80, value=30)
adspend = st.number_input("Ad Spend (₹)", min_value=0, value=1000)
time_on_site = st.number_input("Time on Site (seconds)", min_value=0, value=60)

#build full input row(21 features)

input_df = pd.DataFrame([[0]*len(feature_names)],columns=feature_names)

input_df['Age'] = age
input_df['AdSpend'] = adspend
input_df['TimeOnSite']= time_on_site

# Predict button

if st.button("Predict Conversion"):
    prediction = model.predict(input_df)

    if prediction[0] == 1:
        st.success("The customer is **likely to convert** 👍")
    else:
        st.error("The customer is **not likely to convert** 👎")