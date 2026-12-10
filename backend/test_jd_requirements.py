from app.services.jd_loader import extract_text_from_jd
from app.services.text_cleaner import clean_text
from app.services.jd_requirement_extractor import extract_jd_requirements


pdf_path = "../documents/sample_jd.pdf"


# Step 1: Load JD
raw_text = extract_text_from_jd(pdf_path)

# Step 2: Clean JD
cleaned_text = clean_text(raw_text)

# Step 3: Extract requirements
requirements = extract_jd_requirements(cleaned_text)


print("\n========== JOB REQUIREMENTS ==========\n")


for key, value in requirements.items():

    print(f"\n--- {key.upper()} ---")

    if value:
        print(value)
    else:
        print("Not found")
