from ollama import chat


def generate_answer(question, context):

    prompt = f"""
You are a helpful assistant.

Use only the provided context.

If the answer is not available in the context,
say:
"I couldn't find that information in the document."

Context:
{context}

Question:
{question}

Answer:
"""

    response = chat(
        model="llama3.2:1b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]