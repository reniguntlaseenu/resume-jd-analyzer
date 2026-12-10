from app.services.vector_store import collection
from app.services.embedding_service import generate_embeddings


def retrieve_chunks(query: str, top_k: int = 3):

    # Convert the query into an embedding
    query_embedding = generate_embeddings([query])[0]

    # Search ChromaDB
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    return results
