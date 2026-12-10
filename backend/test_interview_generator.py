from app.services.pdf_loader import extract_text_from_pdf
from app.services.jd_loader import extract_text_from_jd
from app.services.skill_extractor import (
    extract_skills,
    extract_jd_skills
)
from app.services.interview_generator import (
    generate_interview_questions
)


# --------------------------------
# PDF paths
# --------------------------------

resume_path = "../documents/test_resume.pdf"
jd_path = "../documents/sample_jd.pdf"

# --------------------------------
# Extract resume
# --------------------------------

print("Extracting resume...")

resume_text = extract_text_from_pdf(
    resume_path
)


# --------------------------------
# Extract resume skills
# --------------------------------

print("Extracting resume skills...")

resume_skills = extract_skills(
    resume_text
)

print("\nResume skills:")
for skill in resume_skills:
    print("-", skill)


# --------------------------------
# Extract JD
# --------------------------------

print("\nExtracting JD...")

jd_text = extract_text_from_jd(
    jd_path
)


# --------------------------------
# Extract JD skills
# --------------------------------

print("Extracting JD skills...")

jd_skills = extract_jd_skills(
    jd_text
)

print("\nJD skills:")
for skill in jd_skills:
    print("-", skill)


# --------------------------------
# Generate questions
# --------------------------------

print("\nGenerating interview questions...\n")

questions = generate_interview_questions(
    resume_text=resume_text,
    jd_text=jd_text,
    resume_skills=resume_skills,
    jd_skills=jd_skills
)


print("\n========== INTERVIEW QUESTIONS ==========\n")

print(questions)
