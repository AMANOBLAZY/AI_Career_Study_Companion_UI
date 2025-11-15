import streamlit as st
from transformers import pipeline

resume_ai = pipeline("text2text-generation", model="google/flan-t5-large")

st.title("📄 Resume Analyzer")

resume_text = st.text_area("Paste your resume text:", height=250)

if st.button("Analyze Resume"):
    prompt = f"""
    Analyze resume:
    {resume_text}
    Provide:
    1. Strengths
    2. Weaknesses
    3. Missing skills
    4. Jobs suitable
    """
    
    result = resume_ai(prompt, max_length=400)
    st.write(result[0]['generated_text'])
