import streamlit as st

st.title("Grocary Store")
st.subheader("Items")
st.text("Here are muliple grocary items")
st.write("Buy What you Want")

item = st.selectbox("Pick Item: ",["Rice","Oil","Soap","Body Spray","Fruits"])
st.write(f"You buy {item}")
st.success("Thanks for shopping") 

