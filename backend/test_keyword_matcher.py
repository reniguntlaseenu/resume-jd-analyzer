from app.services.pdf_loader import extract_text_from_pdf
from app.services.jd_loader import extract_text_from_jd
from app.services.keyword_matcher import match_keywords


resume_path = "../documents/test_resume.pdf"
jd_path = "../documents/sample_jd.pdf"


print("Extracting resume...")
resume_text = extract_text_from_pdf(resume_path)

print("Extracting JD...")
jd_text = extract_text_from_jd(jd_path)


print("Matching keywords...")

result = match_keywords(
    resume_text,
    jd_text
)


print("\n========== KEYWORD MATCHING ==========\n")

print("MATCHED KEYWORDS:")

for keyword in result["matched"]:
    print("-", keyword)


print("\nMISSING KEYWORDS:")

for keyword in result["missing"]:
    print("-", keyword)


print("\nEXTRA KEYWORDS:")

for keyword in result["extra"]:
    print("-", keyword)
