from app.services.hybrid_search import metadata_search
from app.services.citation_service import create_citation


query = "Does the candidate know Python?"

print("Searching ChromaDB...")
print("Query:", query)

results = metadata_search(
    query=query,
    resume_id=1,
    n_results=3
)

print("\n========== REAL CITATIONS ==========\n")

for i, result in enumerate(results, start=1):

    citation = create_citation(result)

    print(f"--- Citation {i} ---")

    print("Source:", citation["source"])
    print("Document type:", citation["document_type"])
    print("Resume ID:", citation["resume_id"])
    print("Section:", citation["section"])
    print("Chunk:", citation["chunk_index"])

    print("\nEvidence:")
    print(citation["evidence"])

    print("\n" + "-" * 50)
