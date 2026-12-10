from app.services.pdf_loader import extract_text_from_pdf
from app.services.jd_loader import extract_text_from_jd

from app.services.skill_extractor import (
    extract_skills,
    extract_jd_skills
)

from app.services.skill_matcher import match_skills

from app.services.experience_matcher import (
    match_experience
)

from app.services.education_matcher import (
    match_education
)

from app.services.keyword_matcher import (
    match_keywords
)

from app.services.match_scorer import (
    calculate_match_score
)


# -------------------------
# Files
# -------------------------

resume_path = "../documents/test_resume.pdf"
jd_path = "../documents/sample_jd.pdf"


# -------------------------
# Extract resume
# -------------------------

print("Extracting resume...")

resume_text = extract_text_from_pdf(
    resume_path
)

resume_skills = extract_skills(
    resume_text
)


# -------------------------
# Extract JD
# -------------------------

print("Extracting JD...")

jd_text = extract_text_from_jd(
    jd_path
)

jd_skills = extract_jd_skills(
    jd_text
)


# -------------------------
# Skill matching
# -------------------------

print("Matching skills...")

skill_result = match_skills(
    resume_skills,
    jd_skills
)


# -------------------------
# Experience matching
# -------------------------

print("Matching experience...")

experience_result = match_experience(
    resume_text,
    jd_text
)


# -------------------------
# Education matching
# -------------------------

print("Matching education...")

education_result = match_education(
    resume_text,
    jd_text
)


# -------------------------
# Keyword matching
# -------------------------

print("Matching keywords...")

keyword_result = match_keywords(
    resume_text,
    jd_text
)


# -------------------------
# Calculate final score
# -------------------------

print("Calculating final match score...")

score = calculate_match_score(
    skill_result,
    keyword_result,
    experience_result,
    education_result
)


# -------------------------
# Display result
# -------------------------

print("\n========== MATCH SCORE ==========\n")

print(
    "Skill Score:",
    score["skill_score"]
)

print(
    "Keyword Score:",
    score["keyword_score"]
)

print(
    "Experience Score:",
    score["experience_score"]
)

print(
    "Education Score:",
    score["education_score"]
)

print(
    "FINAL MATCH SCORE:",
    score["final_match_score"],
    "%"
)
