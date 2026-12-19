import streamlit as st
from groq import Groq 

st.set_page_config(page_title="myapp_llm",layout="centered")

st.title("AI Interview Assistent")

st.caption("Launched by Sharanya NR")

st.caption("This application generates Questions and answers for interviews")

with st.sidebar:
    st.title("Menu")

    page = st.radio("Navigation", ["Page Info", "Profile"])

    if page == "Page Info":
        st.subheader("About the Application")
        st.write("""
        AI Interview Assistant generates interview
        questions and answers based on the selected
        job role and difficulty level.
        """)

    elif page == "Profile":
        st.title("Welcome to My Profile! 👋")
        st.subheader("Hello, I'm Sharanya NR!")

        st.write("""
        I am a passionate engineering student pursuing
        B.E. in Artificial Intelligence and Machine Learning.

        I am interested in Generative AI, Agentic AI,
        Deep Learning and Machine Learning.
        """)

        st.divider()

        st.subheader("🎓 Academic Details")
        st.write("Name: Sharanya NR")
        st.write("USN: Your 1SV24AI039")
        st.write("Department: AI & ML")
        st.write("College: Shridevi Institute of Engineering")
        st.write("Year: 3rd Year")
        st.write("Hobbies:Travelling,Listening music")

        st.divider()

        st.subheader("💡 Interests")
        st.write("Generative AI, Agentic AI, Deep Learning")

        st.success("Thank you for visiting my profile! 😊")

role=st.selectbox("Job role",["Python developer","ML developer","Data Analyst","Software Engineer","Devops Engineer","Network Engineer"])

Difficulty=st.selectbox("Difficulty",["Beginner","Intermediate","Advanced"])

mymodel=st.selectbox("Model",["qwen/qwen3.8-27b","openai/gpt-oss-120b","openai/gpt-oss-20b"])

nq = st.slider("Select number of questions", 1,10,5)

key=st.secrets['GROQ_API_KEY']

prompt= "Give" + str(nq) + "Frequently asked Interview Questions with Answers for the job role " + role + " with " + Difficulty + "Difficulty level"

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
