import streamlit as st

st.title("Welcome to App 2")
age = st.slider("Enter your age:",1, 100)
city = st.selectbox("choose your city:", ["New Delhi", "Mumbai", "Pune", "Nashik" , "Bangalore"])

if st.button("Show Details"):
    st.write("age", age)
    st.write("city", city)