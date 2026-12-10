from app.services.skill_extractor import extract_skills


resume_text = """
TECHNICAL SKILLS

Programming Languages: Python, SQL

Machine Learning:
Supervised Learning, Classification, Predictive Modeling,
Feature Engineering, Model Evaluation, Model Deployment

Deep Learning:
Neural Networks, Convolutional Neural Networks (CNN),
TensorFlow, Keras

Libraries & Frameworks:
NumPy, Pandas, Matplotlib, Scikit-learn, Streamlit

Tools:
Git, GitHub, Jupyter Notebook, VS Code
"""


print("Extracting skills...")

skills = extract_skills(resume_text)

print("\n========== EXTRACTED SKILLS ==========\n")

for skill in skills:
    print("-", skill)
