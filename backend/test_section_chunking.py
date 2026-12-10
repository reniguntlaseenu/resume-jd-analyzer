from app.services.pdf_loader import extract_text_from_pdf
from app.services.text_cleaner import clean_text
from app.services.resume_section_extractor import extract_resume_sections
from app.services.chunker import chunk_sections


pdf_path = "../documents/test_resume.pdf"

raw_text = extract_text_from_pdf(pdf_path)

cleaned_text = clean_text(raw_text)

sections = extract_resume_sections(cleaned_text)

chunks = chunk_sections(
    sections,
    chunk_size=500,
    overlap=100
)


print(f"Total chunks: {len(chunks)}")

for chunk in chunks:

    print("\n----------------------------")

    print(
        f"Section: {chunk['section']}"
    )

    print(
        f"Chunk: {chunk['chunk_index']}"
    )

    print(
        chunk["text"]
    )
