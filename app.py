import streamlit as st
from engine import run_task
from core.pdf_loader import load_pdf
from utils.pdf_exporter import export_text_to_pdf   # ✅ added

st.set_page_config(page_title="AI Study Buddy", layout="wide")

st.title("📘 AI Study Buddy")
st.write("Summaries • Notes • Flashcards • Q&A • Topic Expansion")

task = st.selectbox(
    "Select Task",
    ["Summary", "Notes", "Flashcards", "Q&A", "Expand"]
)

input_mode = st.radio("Input Type", ["Paste Text", "Upload PDF"])

text = ""

if input_mode == "Paste Text":
    text = st.text_area(
        "Paste your study content here",
        height=300
    )
else:
    pdf = st.file_uploader("Upload PDF", type=["pdf"])
    if pdf:
        text = load_pdf(pdf)

if st.button("Generate"):
    if not text.strip():
        st.warning("Please enter some content")
    else:
        with st.spinner("Generating..."):
            output = run_task(task, text)

        st.subheader("Output")
        st.write(output)

        # ---------------- PDF EXPORT ----------------
        pdf_file = export_text_to_pdf(
            title=f"AI Study Buddy – {task}",
            content=output
        )

        st.download_button(
            label="📄 Download Output as PDF",
            data=pdf_file,
            file_name=f"{task.replace(' ', '_')}.pdf",
            mime="application/pdf"
        )
