from vector_store import (
    load_vector_store,
    search_chunks
)

from rag import generate_answer

print("Loading Database...")

index, chunks = load_vector_store()

print("Ready!")

while True:

    question = input(
        "\nAsk Question (type exit): "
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

    print("\nAnswer:")
    print(answer)