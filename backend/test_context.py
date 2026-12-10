from app.services.retrieval import retrieve_chunks
from app.services.context_builder import build_context


query = """
Does this candidate have Python and Machine Learning experience?
"""


# Retrieve relevant chunks
results = retrieve_chunks(
    query=query,
    top_k=3,
    resume_id=1
)


# Build context
context = build_context(results)


print("\n========== CONSTRUCTED CONTEXT ==========\n")

print(context)
