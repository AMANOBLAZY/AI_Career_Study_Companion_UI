import streamlit as st
from transformers import pipeline

planner = pipeline("text2text-generation", model="google/flan-t5-base")

st.title("📅 Study Planner")

subject = st.text_input("What subject do you want to study?")
hours = st.slider("Hours available per day:", 1, 12, 2)

if st.button("Generate Plan"):
    prompt = f"Create a {hours}-hour/day study plan for {subject}."
    result = planner(prompt, max_length=250)
    st.write(result[0]['generated_text'])
