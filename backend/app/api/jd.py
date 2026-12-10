
from fastapi import APIRouter, Depends, File, UploadFile,HTTPException
from sqlalchemy.orm import Session

from app.database.connection import SessionLocal
from pathlib import Path
from uuid import uuid4
from app.services.upload_validation import save_and_validate_pdf
from app.services.jd_service import save_job_description
from app.services.document_classifier import classify_document
from app.services.chunker import chunk_text
from app.services.embedding_service import generate_embeddings
from app.services.vector_store import store_jd_chunks
from app.services.auth_dependency import get_current_user
from app.models.user import User

router = APIRouter(
    prefix="/jds",
    tags=["Job Descriptions"]
)


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


@router.post("/upload")
async def upload_jd(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    upload_dir = Path("documents/uploads")
    safe_filename = Path(file.filename or "job_description.pdf").name
    file_path = upload_dir / f"{uuid4().hex}.pdf"

    text = await save_and_validate_pdf(
        file=file,
        destination=file_path,
    )
    # Classify document
    document_type = classify_document(text)
    if document_type != "job_description":
        file_path.unlink(missing_ok=True)

        if document_type == "resume":
            raise HTTPException(
                status_code=400,
                detail=(
                    "This appears to be a Resume. "
                    "Please upload a Job Description PDF."
                ),
            )

        raise HTTPException(
            status_code=400,
            detail=(
                "The uploaded PDF does not appear to be "
                "a Job Description."
            ),
        )
    # Save JD to PostgreSQL
    jd = save_job_description(
        db=db,
        filename=safe_filename,
        text=text,
	user_id=current_user.id
    )

    # -----------------------------
    # RAG: Index JD in ChromaDB
    # -----------------------------

    chunks = chunk_text(text)

    if chunks:

        # Convert chunks into text list
        texts = [
            chunk
            for chunk in chunks
        ]

        # Generate embeddings
        embeddings = generate_embeddings(texts)

        # Convert chunks to metadata format
        chunk_objects = []

        for index, chunk in enumerate(chunks):

            chunk_objects.append({
                "section": "JOB_DESCRIPTION",
                "chunk_index": index,
                "text": chunk
            })

        # Store in ChromaDB
        store_jd_chunks(
            chunks=chunk_objects,
            embeddings=embeddings,
            jd_id=jd.id
        )

    return {
        "message": "Job description uploaded successfully",
        "jd_id": jd.id,
        "filename": jd.filename
    }
