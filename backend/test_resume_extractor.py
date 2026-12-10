from app.services.resume_extractor import extract_resume_information
from app.services.pdf_loader import extract_text_from_pdf


pdf_path = "../documents/test_resume.pdf"

resume_text = extract_text_from_pdf(pdf_path)

resume = extract_resume_information(resume_text)

print("\n========== STRUCTURED RESUME ==========\n")

for section, content in resume.items():

    print(f"\n--- {section.upper()} ---")

    if content:
        print(content)
    else:
        print("Not found")
