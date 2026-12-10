from app.services.retrieval import retrieve_chunks


query = """
Does this candidate have Python and Machine Learning experience?
"""


results = retrieve_chunks(
    query=query,
    top_k=3,
    resume_id=1
)


print("\n========== RETRIEVED CHUNKS ==========\n")


documents = results["documents"][0]
distances = results["distances"][0]
metadatas = results["metadatas"][0]


for i, (document, distance, metadata) in enumerate(
    zip(documents, distances, metadatas)
):

    print(f"--- Result {i + 1} ---")

    print("Section:", metadata["section"])

    print("Distance:", distance)

    print("Text:")

    print(document)

    print()
