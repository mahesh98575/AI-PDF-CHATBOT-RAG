# AI PDF Chatbot using RAG

A Retrieval-Augmented Generation (RAG) based PDF chatbot built using:

- FastAPI
- Streamlit
- Ollama
- FAISS
- Sentence Transformers

## Features

- Upload PDFs
- Semantic Search
- Local LLM using Ollama
- Question Answering
- FastAPI Backend
- Streamlit Frontend

## Tech Stack

Python, FAISS, Ollama, FastAPI, Streamlit

## Run

pip install -r requirements.txt

python build_db.py

python -m uvicorn app:app --reload

streamlit run streamlit_app.py