import streamlit as st

st.title("Programing Language Picker")
st.subheader("You Can Pick Your Favourite Programing Language")
st.text("This is interactive Programing Language Picker")
st.write("Pick Your Favourite Programing Language")
lang = st.selectbox("Programmig Language: ",["Python","Java","C","C+", "C#","R"])
st.write(f"You choose {lang}")
st.success(f"Your programng language {lang} is selected")