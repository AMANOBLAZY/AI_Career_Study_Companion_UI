import streamlit as st
import nltk
from transformers import pipeline
from pathlib import Path

summarizer = pipeline("summarization", model="sshleifer/distilbart-cnn-12-6")

st.title("📘 Study Notes Summarizer")

# Input
uploaded_file = st.file_uploader("Upload PDF/Text", type=["pdf", "txt"])
text = st.text_area("OR paste your notes here:", height=200)

if st.button("Generate Summary"):
    if uploaded_file:
        text = uploaded_file.read().decode("utf-8", errors="ignore")

    if len(text) < 50:
        st.error("Please enter at least 50 characters.")
    else:
        st.success("Summary generated below 👇")
        summary = summarizer(text, max_length=180, min_length=60, do_sample=False)
        st.write(summary[0]['summary_text'])
