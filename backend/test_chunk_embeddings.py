from app.services.pdf_loader import extract_text_from_pdf
from app.services.text_cleaner import clean_text
from app.services.resume_section_extractor import extract_resume_sections
from app.services.chunker import chunk_sections
from app.services.embedding_service import generate_embeddings


pdf_path = "../documents/test_resume.pdf"


# 1. Extract resume text
raw_text = extract_text_from_pdf(pdf_path)

# 2. Clean text
cleaned_text = clean_text(raw_text)

# 3. Extract sections
sections = extract_resume_sections(cleaned_text)

# 4. Create chunks
chunks = chunk_sections(
    sections,
    chunk_size=500,
    overlap=100
)


# 5. Extract chunk text
chunk_texts = [
    chunk["text"]
    for chunk in chunks
]


# 6. Generate embeddings
embeddings = generate_embeddings(chunk_texts)


print("Total chunks:", len(chunks))
print("Total embeddings:", len(embeddings))


for i, embedding in enumerate(embeddings[:3]):

    print("\n----------------------------")

    print("Chunk:", i)

    print(
        "Section:",
        chunks[i]["section"]
    )

    print(
        "Vector dimensions:",
        len(embedding)
    )

    print(
        "First 5 values:",
        embedding[:5]
    )
