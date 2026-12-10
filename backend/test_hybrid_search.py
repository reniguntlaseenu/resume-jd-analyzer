from app.services.hybrid_search import hybrid_search


query = "Does the candidate have Python and Machine Learning experience?"


print("Running hybrid search...")

results = hybrid_search(
    query,
    n_results=3
)


print("\n========== HYBRID SEARCH ==========\n")


for i, result in enumerate(results, start=1):

    print(f"--- Result {i} ---")

    print("Keyword score:", result["keyword_score"])

    print("Document:")

    print(result["document"])

    print()
