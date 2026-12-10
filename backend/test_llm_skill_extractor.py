from app.services.pdf_loader import extract_text_from_pdf
from app.services.jd_loader import extract_text_from_jd
from app.services.skill_extractor import extract_skills


resume_path = "../documents/test_resume.pdf"
jd_path = "../documents/sample_jd.pdf"


print("Extracting resume...")

resume_text = extract_text_from_pdf(resume_path)

print("Extracting resume skills...")

resume_skills = extract_skills(resume_text)


print("\n========== RESUME SKILLS ==========\n")

for skill in resume_skills:
    print("-", skill)


print("\nExtracting JD...")

jd_text = extract_text_from_jd(jd_path)

print("Extracting JD skills...")

jd_skills = extract_skills(jd_text)


print("\n========== JD SKILLS ==========\n")

for skill in jd_skills:
    print("-", skill)
