from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import pickle

embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


def create_chunks(text, chunk_size=500):

    chunks = []

    for i in range(0, len(text), chunk_size):
        chunks.append(text[i:i + chunk_size])

    return chunks


def create_vector_store(chunks):

    embeddings = embedding_model.encode(chunks)

    embeddings = np.array(
        embeddings
    ).astype("float32")

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(embeddings)

    return index, chunks


def search_chunks(index, chunks, query, top_k=3):

    query_embedding = embedding_model.encode(
        [query]
    )

    query_embedding = np.array(
        query_embedding
    ).astype("float32")

    distances, indices = index.search(
        query_embedding,
        top_k
    )

    results = []

    for idx in indices[0]:
        results.append(chunks[idx])

    return results


def save_vector_store(index, chunks):

    faiss.write_index(
        index,
        "faiss_db/index.faiss"
    )

    with open(
        "faiss_db/chunks.pkl",
        "wb"
    ) as f:

        pickle.dump(
            chunks,
            f
        )


def load_vector_store():

    index = faiss.read_index(
        "faiss_db/index.faiss"
    )

    with open(
        "faiss_db/chunks.pkl",
        "rb"
    ) as f:

        chunks = pickle.load(f)

    return index, chunks