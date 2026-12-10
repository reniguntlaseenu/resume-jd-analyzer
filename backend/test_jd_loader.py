from app.services.jd_loader import extract_text_from_jd


pdf_path = "../documents/sample_jd.pdf"

text = extract_text_from_jd(pdf_path)

print("Job Description extracted successfully!")
print()
print(text)
