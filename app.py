import streamlit as st
from pathlib import Path

# Apply custom CSS
css_path = Path("assets/style.css")
if css_path.exists():
    st.markdown(f"<style>{css_path.read_text()}</style>", unsafe_allow_html=True)

st.set_page_config(
    page_title="AI Career & Study Companion",
    layout="wide",
)

# Title + Subtitle
st.markdown("""
    <h1 style="text-align:center; color:#d0b3ff;">
        🚀 AI Career & Study Companion
    </h1>
    <p style="text-align:center; font-size:18px; color:#b8a8ff;">
        Your all-in-one AI assistant for studying, careers, resumes & planning.
    </p>
""", unsafe_allow_html=True)

st.write("")  
st.write("")

# Dashboard Cards
features = [
    ("📘 Study Notes Summarizer", "Upload PDFs or paste notes to get AI summaries."),
    ("🧠 Quiz Generator", "Turn notes into smart quizzes for revision."),
    ("🎯 Career Guidance", "AI suggests careers and missing skills."),
    ("📅 Study Planner", "Generate personalized study plans."),
    ("📄 Resume Analyzer", "Upload resume → get feedback + job suggestions."),
    ("📊 Analytics", "Track your study progress & performance."),
]

cols = st.columns(3)

for i, (title, desc) in enumerate(features):
    with cols[i % 3]:
        st.markdown(f"""
            <a href="/{i+1}" target="_self" style="text-decoration:none;">
            <div class="card">
                <h3 style="color:#e6d7ff;">{title}</h3>
                <p style="color:#cfc1ff; font-size:15px;">{desc}</p>
            </div></a>
        """, unsafe_allow_html=True)
        st.write("")
