import streamlit as st
from engine import run_task

st.set_page_config(page_title="AI Study Buddy", layout="wide")

st.title("📘 AI Study Buddy")
st.write("Summaries • Notes • Flashcards • Q&A • Topic Expansion")

task = st.selectbox(
    "Select Task",
    ["Summary", "Notes", "Flashcards", "Q&A", "Expand"]
)

text = st.text_area(
    "Paste your study content here",
    height=300
)

if st.button("Generate"):
    if not text.strip():
        st.warning("Please enter some content")
    else:
        with st.spinner("Generating..."):
            output = run_task(task, text)
        st.subheader("Output")
        st.write(output)
