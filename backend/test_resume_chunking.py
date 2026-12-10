from sqlalchemy import select

from app.database.connection import SessionLocal
from app.models.resume import Resume
from app.services.chunker import chunk_text


db = SessionLocal()

try:
    resume = db.scalar(
        select(Resume).where(Resume.id == 1)
    )

    if resume is None:
        print("Resume not found")
    else:
        chunks = chunk_text(
            resume.text,
            chunk_size=500,
            overlap=50
        )

        print(f"Total chunks: {len(chunks)}")

        for i, chunk in enumerate(chunks, start=1):
            print(f"\n--- Chunk {i} ---")
            print(chunk)

finally:
    db.close()
