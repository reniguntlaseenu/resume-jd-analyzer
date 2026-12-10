from app.services.document_classifier import classify_document


resume_text = """
John Doe

EDUCATION
B.Tech in Computer Science

TECHNICAL SKILLS
Python
SQL
Machine Learning
TensorFlow

PROJECTS
Resume and Job Description Analyzer
Diabetes Prediction using Machine Learning

EXPERIENCE
AI/ML Intern
"""


jd_text = """
Assistant Professor / AI-ML Faculty

JOB DESCRIPTION

RESPONSIBILITIES
Teaching undergraduate students
Conducting research
Mentoring students

REQUIRED QUALIFICATIONS
Knowledge of Artificial Intelligence
Machine Learning
Data Structures
Algorithms
Python
Communication skills

PREFERRED QUALIFICATIONS
Research experience
Teaching experience
"""


print("========== RESUME TEST ==========")

resume_result = classify_document(resume_text)

print("Document type:", resume_result)


print("\n========== JD TEST ==========")

jd_result = classify_document(jd_text)

print("Document type:", jd_result)
