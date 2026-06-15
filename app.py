from fastapi import FastAPI, UploadFile, File
from vector_store import (
    load_vector_store,
    search_chunks
)
from rag import generate_answer
import shutil
import os

app = FastAPI()

index, chunks = load_vector_store()


@app.get("/")
def home():
    return {
        "message": "AI PDF Chatbot Running"
    }


@app.post("/upload")
async def upload_pdf(
    file: UploadFile = File(...)
):

    file_path = os.path.join(
        "uploads",
        file.filename
    )

    with open(
        file_path,
        "wb"
    ) as buffer:

        shutil.copyfileobj(
            file.file,
            buffer
        )

    return {
        "message":
        f"{file.filename} uploaded successfully"
    }

@app.post("/ask")
def ask_question(question: str):

    retrieved_chunks = search_chunks(
        index,
        chunks,
        question
    )

    context = "\n".join(retrieved_chunks)

    answer = generate_answer(
        question,
        context
    )

    return {
        "question": question,
        "answer": answer,
        "context": retrieved_chunks
    }