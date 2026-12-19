import streamlit as st
from groq import Groq 

st.set_page_config(page_title="myapp_llm",layout="centered")

st.title("AI Interview Assistent")

st.caption("Launched by Sharanya NR")

elif page == "Profile":
    st.title("Welcome to My Profile! 👋")
    st.subheader("Hello, I'm Sharanya NR!")

    st.write("""
    Welcome to my personal profile.

    I am a passionate and enthusiastic engineering student
    currently pursuing my B.E. in Artificial Intelligence
    and Machine Learning.

    I am interested in exploring Artificial Intelligence,
    Machine Learning, Generative AI and Agentic AI.
    I enjoy learning new technologies, building hands-on
    projects and improving my knowledge and skills.

    I believe in continuous learning and growing through
    practical experience.
    """)

    st.divider()

    st.subheader("🎓 Academic Details")
    st.write("**Name:** Sharanya NR")
    st.write("**USN:** 1SV24AI039")
    st.write("**Department:** Artificial Intelligence & Machine Learning")
    st.write("**College:** Shridevi Institute of Engineering")
    st.write("**Year:** 3rd Year")
    st.write("**CGPA:** 8.4")

    st.divider()

    st.subheader("💡 Interests")
    st.write("""
    - Generative AI
    - Agentic AI
    - Deep Learning
    - Artificial Intelligence
    - Continuous Learning
    """)

st.caption("This application generates Questions and answers for interviews")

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
