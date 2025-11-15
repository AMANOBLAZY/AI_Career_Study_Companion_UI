import streamlit as st
from transformers import pipeline

career_ai = pipeline("text2text-generation", model="google/flan-t5-base")

st.title("🎯 Career Guidance")

skills = st.text_area("Enter your skills:")
goal = st.text_input("Dream job role:")

if st.button("Get Career Path"):
    prompt = f"""
    User skills: {skills}
    Dream job: {goal}
    Provide:
    1. Missing skills
    2. Career roadmap
    3. Courses to learn
    """
    
    result = career_ai(prompt, max_length=300)
    st.write(result[0]['generated_text'])
