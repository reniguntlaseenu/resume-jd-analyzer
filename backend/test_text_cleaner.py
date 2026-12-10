from app.services.jd_loader import extract_text_from_jd
from app.services.text_cleaner import clean_text


pdf_path = "../documents/sample_jd.pdf"

raw_text = extract_text_from_jd(pdf_path)

cleaned_text = clean_text(raw_text)

print("========== RAW TEXT ==========")
print(raw_text[:1000])

print("\n\n========== CLEANED TEXT ==========")
print(cleaned_text[:1000])
