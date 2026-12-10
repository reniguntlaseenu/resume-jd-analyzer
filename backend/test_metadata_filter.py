from app.services.hybrid_search import metadata_search


query = "Python Machine Learning"


print("Searching resume using metadata filter...")


results = metadata_search(
    query=query,
    resume_id=1,
   section="TECHNICAL SKILLS",
	 n_results=5
)


print("\n========== METADATA FILTER SEARCH ==========\n")


for i, result in enumerate(
    results,
    start=1
):

    print(f"--- Result {i} ---")

    print("Metadata:")
    print(result["metadata"])

    print("\nDocument:")
    print(result["document"])

    print()
