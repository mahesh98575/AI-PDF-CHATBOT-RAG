import os

from pdf_reader import extract_text

from vector_store import (
    create_chunks,
    create_vector_store,
    save_vector_store
)

all_text = ""

for file in os.listdir("uploads"):

    if file.endswith(".pdf"):

        path = os.path.join(
            "uploads",
            file
        )

        print(
            f"Reading {file}"
        )

        all_text += extract_text(path)

print("Creating Chunks...")

chunks = create_chunks(all_text)

print("Creating Vector Store...")

index, chunks = create_vector_store(
    chunks
)

print("Saving Database...")

save_vector_store(
    index,
    chunks
)

print("Database Created Successfully")