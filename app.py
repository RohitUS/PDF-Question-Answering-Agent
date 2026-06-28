import streamlit as st
from src.agent import ask_pdf

st.set_page_config(page_title="PDF AI Agent")

st.title("📄 PDF AI Agent using Gemini")

question = st.text_input(
    "Ask a question about the PDF:"
)

if st.button("Submit"):

    if question:

        answer = ask_pdf(question)

        st.write(answer)