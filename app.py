import streamlit as st
import groq as Groq

st.set_page_config(page_title="myapp_llm",layout="centered")

st.title("AI Interview Assistent")

st.caption("Launched by Sharanya NR")

st.caption("This application generates Questions and answers for interviews")

role=st.selectbox("Job role",["python developer","ML developer","Data Analyst","Software Engineer","Devops Engineer","Network Engineer"])

Difficulty=st.selectbox("Difficulty",["Beginner","Intermediate","Advanced"])

model=st.selectbox("Model",["qwen/qwen3.8-27b","openai/gpt-oss-120b","openai/gpt-oss-20b"])

key=st.secrets['GROQ_API_KEY']

prompt="Give 5 Frequently asked Interview Questions with Answers for the job role " + role + " with " + Difficulty + "Difficulty level"
