from app.services.pdf_loader import extract_text_from_pdf
from app.services.jd_loader import extract_text_from_jd
from app.services.skill_extractor import extract_skills, extract_jd_skills
from app.services.missing_skill_detector import detect_missing_skills
from app.services.skill_recommender import recommend_missing_skills


resume_path = "../documents/test_resume.pdf"
jd_path = "../documents/sample_jd.pdf"


# -------------------------
# 1. Extract resume
# -------------------------

print("Extracting resume...")

resume_text = extract_text_from_pdf(resume_path)


# -------------------------
# 2. Extract resume skills
# -------------------------

print("Extracting resume skills...")

resume_skills = extract_skills(resume_text)


# -------------------------
# 3. Extract JD
# -------------------------

print("Extracting JD...")

jd_text = extract_text_from_jd(jd_path)


# -------------------------
# 4. Extract JD skills
# -------------------------

print("Extracting JD skills...")

jd_skills = extract_jd_skills(jd_text)


# -------------------------
# 5. Detect missing skills
# -------------------------

print("Detecting missing skills...")

missing_skills = detect_missing_skills(
    resume_skills,
    jd_skills
)


print("\n========== MISSING SKILLS ==========\n")

for skill in missing_skills:
    print("-", skill)


# -------------------------
# 6. Generate recommendations
# -------------------------

print("\nGenerating skill recommendations...\n")

recommendations = recommend_missing_skills(
    resume_text,
    jd_text,
    missing_skills
)


print("\n========== SKILL RECOMMENDATIONS ==========\n")

print(recommendations)
