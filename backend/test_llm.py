from app.services.llm_service import generate_answer


prompt = """
You are a helpful assistant.

Answer the following question in one sentence.

Question:
What is Python?
"""


answer = generate_answer(prompt)


print("\n========== LLM ANSWER ==========\n")

print(answer)
