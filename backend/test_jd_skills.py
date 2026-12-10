from app.services.skill_extractor import extract_jd_skills
from app.services.jd_loader import extract_text_from_jd


pdf_path = "../documents/sample_jd.pdf"

jd_text = extract_text_from_jd(pdf_path)

print("Extracting JD skills...")

skills = extract_jd_skills(jd_text)

print("\n========== JD SKILLS ==========\n")

for skill in skills:
    print("-", skill)
