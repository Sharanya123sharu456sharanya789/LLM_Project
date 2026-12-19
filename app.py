import streamlit as st
import groq as Groq

st.set_page_config(page_title="myapp_llm",layout="centered")

st.title("AI Interview Assistent")

st.caption("Launched by Sharanya NR")

st.caption("This application generates Questions and answers for interviews")

role=st.selectbox("Job role",["python developer","ML developer","Data Analyst","Software Engineer","Devops Engineer","Network Engineer"])

role=st.selectbox("Difficulty",["Beginner","Intermediate","Advanced"])
