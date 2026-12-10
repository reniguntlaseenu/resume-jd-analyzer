from fastapi import APIRouter, Depends, File, UploadFile, HTTPException
from sqlalchemy.orm import Session

from app.database.connection import SessionLocal
from pathlib import Path
from uuid import uuid4
from app.services.upload_validation import save_and_validate_pdf
from app.services.resume_service import save_resume
from app.services.document_classifier import classify_document
from app.services.resume_section_extractor import extract_resume_sections
from app.services.chunker import chunk_sections
from app.services.embedding_service import generate_embeddings
from app.services.vector_store import store_resume_chunks
from app.services.auth_dependency import get_current_user
from app.models.user import User

router = APIRouter(
    prefix="/resumes",
    tags=["Resumes"]
)


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


@router.post("/upload")
async def upload_resume(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user:User =Depends(get_current_user)
):

    upload_dir = Path("documents/uploads")
    safe_filename = Path(file.filename or "resume.pdf").name
    file_path = upload_dir / f"{uuid4().hex}.pdf"

    text = await save_and_validate_pdf(
        file=file,
        destination=file_path,
    )
    # Classify document
    document_type = classify_document(text)

    # Reject incorrect document
    if document_type != "resume":
        file_path.unlink(missing_ok=True)
        if document_type == "job_description":
            raise HTTPException(
                status_code=400,
                detail="This appears to be a Job Description. Please upload a Resume PDF."
            )

        raise HTTPException(
            status_code=400,
            detail="The uploaded PDF does not appear to be a Resume."
        )

    # Save resume to PostgreSQL
    resume = save_resume(
        db=db,
        filename=safe_filename,
        text=text,
	user_id=current_user.id
    )

    # -------------------------------
    # RAG: Index resume in ChromaDB
    # -------------------------------

    # Extract resume sections
    sections = extract_resume_sections(text)

    # Create chunks
    chunks = chunk_sections(sections)

    # Generate embeddings and store them
    if chunks:

        texts = [
            chunk["text"]
            for chunk in chunks
        ]

        embeddings = generate_embeddings(texts)

        store_resume_chunks(
            chunks=chunks,
            embeddings=embeddings,
            resume_id=resume.id
        )

    return {
        "message": "Resume uploaded successfully",
        "resume_id": resume.id,
        "filename": resume.filename
    }
