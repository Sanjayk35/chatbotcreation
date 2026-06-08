import streamlit as st
import google.generativeai as gen
gen.configure(api_key="GIVE YOU API KEY")
model = gen.GenerativeModel("gemini-2.5-flash")
qns=st.text_input("Enter your question here")
if st.button("submit"):
    res=model.generate_content(qns)
    st.write(res.text)
    