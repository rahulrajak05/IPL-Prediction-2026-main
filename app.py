import streamlit as st
import pandas as pd
import pickle

model = pickle.load(open("ipl_model.pkl", "rb"))

st.title("IPL 2026 Winner Prediction")

team1 = st.selectbox("Select Team 1",
                     ["CSK","MI","RCB","KKR"])

team2 = st.selectbox("Select Team 2",
                     ["CSK","MI","RCB","KKR"])

toss_winner = st.selectbox("Toss Winner",
                           [team1, team2])

toss_decision = st.selectbox(
    "Toss Decision",
    ["bat","field"]
)

if st.button("Predict Winner"):
    prediction = model.predict([[1,2,1,0,5]])

    st.success(f"Predicted Winner: {prediction}")