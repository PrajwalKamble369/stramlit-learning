import streamlit as st

st.title("Hello Data Scientiest Community")
st.subheader("Made With Stramlit")
st.text("Welcome to first interactive app")
st.write("Choose your favourite algorithm")

algo = st.selectbox("Your Fav Algo: ", ["Logistic Regression", "Linear Regression","SVM","Ramdom Forest"])

st.write(f"You choose {algo}. Excellent Choice")
st.success("Your Model has been selecte")