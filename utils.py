
# ============================================================
# UTILS.PY
# Small helper functions for the AI Interviewer application.
# ============================================================

import os

import streamlit as st
from dotenv import load_dotenv
from pypdf import PdfReader


# Step 1: Load API keys from the .env file.
load_dotenv()


# Friendly error messages used throughout the application.
E3 = "That file is not a PDF. Please upload your resume as a .pdf file."

E4 = (
    "I couldn't find any text in this PDF. It may be a scanned picture. "
    "Please upload a PDF where you can select and copy the text."
)

E5 = (
    "I couldn't open this PDF. It may be damaged or password-protected. "
    "Please try another file."
)


# Find an API key in .env or Streamlit deployment secrets.
def get_key(name):
    value = os.getenv(name)

    if value:
        return value

    try:
        value = st.secrets[name]
    except Exception:
        value = None

    if not value:
        raise Exception(
            f"A required API key is missing. Open your .env file, "
            f"add {name}, and restart the app."
        )

    return value


# Read the uploaded PDF resume without saving it to disk.
def read_resume(uploaded_file):
    if not uploaded_file.name.lower().endswith(".pdf"):
        raise Exception(E3)

    try:
        reader = PdfReader(uploaded_file)

        if reader.is_encrypted:
            raise Exception(E5)

        pages = [page.extract_text() or "" for page in reader.pages]
        resume_text = "\n\n".join(pages).strip()

    except Exception as e:
        if str(e) == E5:
            raise
        raise Exception(E5) from e

    if len(resume_text) < 100:
        raise Exception(E4)

    return resume_text[:6000]


# Remove extra spaces and line breaks from user-provided text.
def clean_one_line(text, max_length):
    cleaned = " ".join(str(text).split())
    return cleaned[:max_length]
