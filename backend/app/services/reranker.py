from sentence_transformers import CrossEncoder


# Reranking model
model = CrossEncoder(
    "cross-encoder/ms-marco-MiniLM-L-6-v2"
)


def rerank_results(query: str, documents: list[str]):
    """
    Rerank retrieved documents according to
    their relevance to the query.
    """

    if not documents:
        return []

    # Create query-document pairs
    pairs = [
        [query, document]
        for document in documents
    ]

    # Calculate relevance scores
    scores = model.predict(pairs)

    results = []

    for document, score in zip(documents, scores):

        results.append({
            "document": document,
            "score": float(score)
        })

    # Highest score first
    results.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return results
