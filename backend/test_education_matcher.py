from app.services.pdf_loader import extract_text_from_pdf
from app.services.jd_loader import extract_text_from_jd
from app.services.education_matcher import match_education


resume_path = "../documents/test_resume.pdf"
jd_path = "../documents/sample_jd.pdf"


print("Extracting resume...")
resume_text = extract_text_from_pdf(resume_path)

print("Extracting JD...")
jd_text = extract_text_from_jd(jd_path)


print("Matching education...")

result = match_education(
    resume_text,
    jd_text
)


print("\n========== EDUCATION MATCHING ==========\n")

for key, value in result.items():
    print(f"{key}: {value}")
