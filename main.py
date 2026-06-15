from pdf_reader import extract_text

from vector_store import (
    create_chunks,
    create_vector_store,
    search_chunks
)

from rag import generate_answer


PDF_PATH = "uploads/sample.pdf"

print("Reading PDF...")

text = extract_text(PDF_PATH)

print("Creating Chunks...")

chunks = create_chunks(text)

print("Creating Vector Store...")

index, chunks = create_vector_store(chunks)

print("\nPDF Loaded Successfully!\n")

while True:

    question = input(
        "\nAsk Question (type exit to quit): "
    )

    if question.lower() == "exit":
        break

    retrieved_chunks = search_chunks(
        index,
        chunks,
        question
    )

    context = "\n".join(
        retrieved_chunks
    )

    answer = generate_answer(
        question,
        context
    )

    print("\nRetrieved Context:")
    print(context[:1000])