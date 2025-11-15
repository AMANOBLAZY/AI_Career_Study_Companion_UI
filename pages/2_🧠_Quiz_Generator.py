import streamlit as st
from transformers import pipeline

qa_gen = pipeline("text2text-generation", model="google/flan-t5-base")

st.title("🧠 Quiz Generator")

text = st.text_area("Paste notes to generate quiz:", height=200)

if st.button("Generate Quiz"):
    if len(text) < 50:
        st.error("Enter more detailed content.")
    else:
        response = qa_gen(f"Generate 5 MCQ questions from: {text}", max_length=300)
        st.write(response[0]['generated_text'])
