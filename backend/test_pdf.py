from app.services.pdf_loader import extract_text_from_pdf


file_path = "../documents/test_resume.pdf"

text = extract_text_from_pdf(file_path)

print(text)
