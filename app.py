import streamlit as st
import pandas as pd

st.title("Bank Fraud Detection")
st.write("Enter transaction details to check fraud risk.")

amount = st.number_input("Transaction Amount", min_value=0, value=5000)
hour = st.slider("Transaction Hour", 0, 23, 12)
location = st.selectbox("Location", ["Home City", "Other City", "Foreign"])
device = st.selectbox("Device", ["Known Device", "New Device"])

if st.button("Check Fraud"):
    score = 0
    if amount > 50000:
        score += 40
    elif amount > 20000:
        score += 20
    if hour < 5:
        score += 25
    if location == "Foreign":
        score += 25
    elif location == "Other City":
        score += 10
    if device == "New Device":
        score += 20
    st.write("Fraud Risk Score:", score, "%")
    if score >= 50:
        st.error("High Risk: Possible Fraud Transaction")
    elif score >= 25:
        st.warning("Medium Risk: Verify Transaction")
    else:
        st.success("Low Risk: Safe Transaction")

st.subheader("Sample Transactions")
data = pd.DataFrame({
    "Amount": [1200, 75000, 3000, 95000, 4500],
    "Hour": [10, 2, 14, 3, 18],
    "Status": ["Safe", "Fraud", "Safe", "Fraud", "Safe"]
})
st.dataframe(data)
