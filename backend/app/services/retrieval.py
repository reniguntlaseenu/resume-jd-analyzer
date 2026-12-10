import chromadb

from app.services.embedding_service import generate_embedding


CHROMA_PATH = "../chroma_db"


client = chromadb.PersistentClient(
    path=CHROMA_PATH
)


collection = client.get_or_create_collection(
    name="resume_documents"
)


def retrieve_resume_chunks(
    query: str,
    top_k: int = 3,
    resume_id: int | None = None,
    query_embedding=None
):

    if query_embedding is None:
        query_embedding = generate_embedding(query)

    where = None

    if resume_id is not None:
        where = {
            "resume_id": str(resume_id)
        }

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k,
        where=where
    )

    return results


def retrieve_jd_chunks(
    query: str,
    top_k: int = 3,
    jd_id: int | None = None,
    query_embedding=None
):

    if query_embedding is None:
        query_embedding = generate_embedding(query)

    where = None

    if jd_id is not None:
        where = {
            "jd_id": str(jd_id)
        }

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k,
        where=where
    )

    return results


def retrieve_resume_and_jd(
    query: str,
    resume_id: int,
    jd_id: int,
    top_k: int = 3
):

    # Generate the embedding only once
    query_embedding = generate_embedding(query)

    resume_results = retrieve_resume_chunks(
        query=query,
        top_k=top_k,
        resume_id=resume_id,
        query_embedding=query_embedding
    )

    jd_results = retrieve_jd_chunks(
        query=query,
        top_k=top_k,
        jd_id=jd_id,
        query_embedding=query_embedding
    )

    return {
        "resume": resume_results,
        "jd": jd_results
    }


def retrieve_chunks(
    query: str,
    top_k: int = 3,
    resume_id: int | None = None,
):
    """Retrieve relevant chunks from a resume."""
    return retrieve_resume_chunks(
        query=query,
        top_k=top_k,
        resume_id=resume_id,
    )
