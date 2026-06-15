import streamlit as st
import requests

st.title("📚 AI PDF Chatbot")

question = st.text_input(
    "Ask a question about your PDFs"
)

if st.button("Ask"):

    try:

        response = requests.post(
            "http://127.0.0.1:8000/ask",
            params={
                "question": question
            }
        )

        answer = response.json()["answer"]

        st.success(answer)

    except Exception as e:

        st.error(
            f"Error: {e}"
        )