import streamlit as st
from groq import Groq

st.set_page_config(page_title="myapp_llm",layout="centered")

st.title("AI Interview Assistent")

st.caption("Launched by Sharanya NR")

st.caption("This application generates Questions and answers for interviews")

role=st.selectbox("Job role",["Python developer","ML developer","Data Analyst","Software Engineer","Devops Engineer","Network Engineer"])

Difficulty=st.selectbox("Difficulty",["Beginner","Intermediate","Advanced"])

mymodel=st.selectbox("Model",["qwen/qwen3.8-27b","openai/gpt-oss-120b","openai/gpt-oss-20b"])

nq = st.slider("Select number of questions", min_value=1, max_value=10, value=1)

key=st.secrets['GROQ_API_KEY']

prompt="Give " + nq + " Frequently asked Interview Questions with Answers for the job role " + role + " with " + Difficulty + "Difficulty level"

client=Groq(api_key=key)

if st.button("Generate"):
  response=client.chat.completions.create(
    model=mymodel,
    messages=[
      {
        "role":"system",
        "content":"You are an expert and experiecnced Technical interviewer"
      },
      {
        "role":"user",
        "content":prompt
      }],
    temperature=0.3
  )

  st.write(response.choices[0].message.content)
 
st.caption("Powered by Github and Streamlit")
