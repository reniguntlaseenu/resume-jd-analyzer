from app.services.hybrid_search import hybrid_search
from app.services.reranker import rerank_results


query = "Does the candidate have Python and Machine Learning experience?"


print("Running hybrid search...")

hybrid_results = hybrid_search(
    query,
    n_results=3
)


documents = [
    result["document"]
    for result in hybrid_results
]


print("\nRunning reranker...")

reranked_results = rerank_results(
    query,
    documents
)


print("\n========== RERANKED RESULTS ==========\n")


for i, result in enumerate(
    reranked_results,
    start=1
):

    print(f"--- Result {i} ---")

    print(
        "Relevance score:",
        result["score"]
    )

    print("Document:")

    print(result["document"])

    print()
