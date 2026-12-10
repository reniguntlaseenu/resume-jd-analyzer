from app.services.pdf_loader import extract_text_from_pdf
from app.services.jd_loader import extract_text_from_jd
from app.services.skill_extractor import extract_skills
from app.services.skill_extractor import extract_jd_skills
from app.services.skill_matcher import match_skills
from app.services.ats_optimizer import generate_ats_suggestions


resume_path = "../documents/test_resume.pdf"
jd_path = "../documents/sample_jd.pdf"


print("Extracting resume...")
resume_text = extract_text_from_pdf(resume_path)

print("Extracting resume skills...")
resume_skills = extract_skills(resume_text)


print("Extracting JD...")
jd_text = extract_text_from_jd(jd_path)

print("Extracting JD skills...")
jd_skills = extract_jd_skills(jd_text)


print("Matching skills...")
skill_result = match_skills(
    resume_skills,
    jd_skills
)


missing_skills = skill_result["missing"]
matched_skills = skill_result["matched"]


print("Generating ATS optimization suggestions...")

result = generate_ats_suggestions(
    resume_text=resume_text,
    jd_text=jd_text,
    missing_skills=missing_skills,
    skill_score=0,
    keyword_score=18,
    experience_score=100,
    education_score=100
)

print("\n========== ATS OPTIMIZATION ==========\n")

print("ATS SCORE:", result["ats_score"], "/100")

print("\nSuggestions:")
print(result["suggestions"])
