from app.services.retrieval import retrieve_chunks
from app.services.context_builder import build_context
from app.services.prompt_builder import build_analysis_prompt


query = """
Does this candidate have Python and Machine Learning experience?
"""


# Step 1: Retrieve
results = retrieve_chunks(
    query=query,
    top_k=3,
    resume_id=1
)


# Step 2: Build context
context = build_context(results)


# Step 3: Build prompt
prompt = build_analysis_prompt(
    query=query,
    context=context
)


print("\n========== FINAL PROMPT ==========\n")

print(prompt)
