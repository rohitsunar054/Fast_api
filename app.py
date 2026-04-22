import streamlit as st
import requests

st.title("ChatGPT API Example") 

a=st.number_input("Enter A ")
b=st.number_input("Enter B ")

if st.button("Add"):
    url = f"http://localhost:8000/add?a={a}&b={b}"
    res = requests.get(url)
    st.write(res.json())
    # streamlit run app.py