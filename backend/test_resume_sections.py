from app.services.pdf_loader import extract_text_from_pdf
from app.services.text_cleaner import clean_text
from app.services.resume_section_extractor import extract_resume_sections


pdf_path = "../documents/test_resume.pdf"

# Step 1: Extract PDF text
raw_text = extract_text_from_pdf(pdf_path)

# Step 2: Clean the text
cleaned_text = clean_text(raw_text)

# Step 3: Extract sections
sections = extract_resume_sections(cleaned_text)


print("\n========== RESUME SECTIONS ==========\n")

for section_name, content in sections.items():

    print(f"\n--- {section_name} ---")
    print(content[:500])
