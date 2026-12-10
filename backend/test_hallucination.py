from app.services.answer_generator import generate_grounded_answer


context = """
TECHNICAL SKILLS:

Programming Languages: Python, SQL

Machine Learning:
Supervised Learning, Classification,
Predictive Modeling

Deep Learning:
TensorFlow, Keras

INTERNSHIP EXPERIENCE:

Machine Learning Intern — Pluto Academy

Applied machine learning concepts and used Python
for model building and evaluation.
"""


print("========== TEST 1: SUPPORTED INFORMATION ==========\n")

query = "Does the candidtae have AWS experience?"

answer = generate_grounded_answer(
    query,
    context
)

print("Question:", query)
print("\nAnswer:")
print(answer)
