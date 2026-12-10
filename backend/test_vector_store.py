from app.services.pdf_loader import extract_text_from_pdf
from app.services.text_cleaner import clean_text
from app.services.resume_section_extractor import extract_resume_sections
from app.services.chunker import chunk_sections
from app.services.embedding_service import generate_embeddings
from app.services.vector_store import store_chunks, collection


pdf_path = "../documents/test_resume.pdf"


# 1. Load resume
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

# 5. Get chunk text
texts = [
    chunk["text"]
    for chunk in chunks
]

# 6. Generate embeddings
embeddings = generate_embeddings(texts)

# 7. Store in ChromaDB
count = store_chunks(
    chunks,
    embeddings,
    resume_id=1
)

print("Chunks stored successfully!")
print("Number of chunks:", count)


# 8. Verify ChromaDB
result = collection.get()

print("Total documents in ChromaDB:", len(result["ids"]))

print("IDs:")
print(result["ids"])

print("\nMetadatas:")
for metadata in result["metadatas"]:
	print(metadata)
