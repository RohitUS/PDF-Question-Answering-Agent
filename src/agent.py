import os

from dotenv import load_dotenv

from src.pdf_loader import load_pdf
from src.text_splitter import split_documents
from src.vector_store import create_vector_store
from src.llm import get_llm

load_dotenv()

PDF_PATH = r"C:\soumya\learning programs\AI_agent_project\pdf-ai-agent\data\ROHIT U SALABANNAVAR RESUME.pdf"

documents = load_pdf(PDF_PATH)

chunks = split_documents(documents)

db = create_vector_store(chunks)

retriever = db.as_retriever()

llm = get_llm()

def ask_pdf(question):

    docs = retriever.invoke(question)

    context = "\n".join(
        [doc.page_content for doc in docs]
    )

    prompt = f"""
    Answer only from the PDF.

    Context:
    {context}

    Question:
    {question}
    """

    response = llm.invoke(prompt)

    return response.content