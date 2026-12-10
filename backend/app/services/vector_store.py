import chromadb


CHROMA_PATH = "../chroma_db"

client = chromadb.PersistentClient(
    path=CHROMA_PATH
)

collection = client.get_or_create_collection(
    name="resume_documents"
)


def store_resume_chunks(
    chunks: list[dict],
    embeddings: list[list[float]],
    resume_id: int
):

    ids = []
    documents = []
    metadatas = []

    for i, chunk in enumerate(chunks):

        ids.append(
            f"resume_{resume_id}_chunk_{i}"
        )

        documents.append(
            chunk["text"]
        )

        metadatas.append({
            "resume_id": str(resume_id),
            "section": chunk["section"],
            "chunk_index": str(chunk["chunk_index"]),
            "document_type": "resume",
            "source": "resume_pdf"
        })

    collection.add(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )

    return len(ids)


def store_jd_chunks(
    chunks: list[dict],
    embeddings: list[list[float]],
    jd_id: int
):

    ids = []
    documents = []
    metadatas = []

    for i, chunk in enumerate(chunks):

        ids.append(
            f"jd_{jd_id}_chunk_{i}"
        )

        documents.append(
            chunk["text"]
        )

        metadatas.append({
            "jd_id": str(jd_id),
            "section": chunk["section"],
            "chunk_index": str(chunk["chunk_index"]),
            "document_type": "job_description",
            "source": "jd_pdf"
        })

    collection.add(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )

    return len(ids)


def store_chunks(
    chunks: list[dict],
    embeddings: list[list[float]],
    resume_id: int,
):
    """Store resume chunks using the existing vector-store logic."""
    return store_resume_chunks(
        chunks=chunks,
        embeddings=embeddings,
        resume_id=resume_id,
    )
