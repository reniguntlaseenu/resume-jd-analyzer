import re

from app.services.vector_store import collection


def keyword_search(query: str, documents: list[str]):
    """
    Find documents containing important query keywords.
    """

    query_words = set(
        re.findall(r"\b[a-zA-Z0-9+#.-]+\b", query.lower())
    )

    results = []

    for document in documents:

        document_words = set(
            re.findall(
                r"\b[a-zA-Z0-9+#.-]+\b",
                document.lower()
            )
        )

        matches = query_words.intersection(document_words)

        if matches:
            results.append({
                "document": document,
                "keyword_matches": len(matches)
            })

    results.sort(
        key=lambda x: x["keyword_matches"],
        reverse=True
    )

    return results


def hybrid_search(query: str, n_results: int = 3):

    # -------------------------
    # 1. Vector search
    # -------------------------

    vector_results = collection.query(
        query_texts=[query],
        n_results=n_results
    )

    vector_documents = vector_results["documents"][0]


    # -------------------------
    # 2. Keyword search
    # -------------------------

    keyword_results = keyword_search(
        query,
        vector_documents
    )


    # -------------------------
    # 3. Combine results
    # -------------------------

    combined = []

    for document in vector_documents:

        keyword_score = 0

        for result in keyword_results:

            if result["document"] == document:
                keyword_score = result["keyword_matches"]
                break

        combined.append({
            "document": document,
            "keyword_score": keyword_score
        })


    # -------------------------
    # 4. Sort
    # -------------------------

    combined.sort(
        key=lambda x: x["keyword_score"],
        reverse=True
    )

    return combined
def metadata_search(
    query: str,
    resume_id: int = None,
    section: str = None,
    n_results: int = 3
):
    """
    Search ChromaDB using metadata filters.
    """

    conditions = []

    if resume_id is not None:
        conditions.append({
            "resume_id": str(resume_id)
        })

    if section is not None:
        conditions.append({
            "section": section
        })

    if len(conditions) == 0:
        where = None

    elif len(conditions) == 1:
        where = conditions[0]

    else:
        where = {
            "$and": conditions
        }

    results = collection.query(
        query_texts=[query],
        n_results=n_results,
        where=where
    )

    documents = results["documents"][0]

    metadatas = results["metadatas"][0]

    output = []

    for document, metadata in zip(
        documents,
        metadatas
    ):
        output.append({
            "document": document,
            "metadata": metadata
        })

    return output
