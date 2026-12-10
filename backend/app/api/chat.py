from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import SessionLocal
from app.database.redis import redis_client

from app.models.resume import Resume
from app.models.job_description import JobDescription
from app.models.user import User

from app.services.auth_dependency import get_current_user
from app.services.retrieval import retrieve_resume_and_jd
from app.services.context_builder import build_context
from app.services.answer_generator import generate_grounded_answer


router = APIRouter(
    prefix="/chat",
    tags=["RAG Chat"]
)


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


@router.post("/")
def chat(
    resume_id: int,
    jd_id: int,
    question: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    # --------------------------------------------------
    # 1. Check Resume ownership
    # --------------------------------------------------

    resume = db.query(Resume.id).filter(
        Resume.id == resume_id,
        Resume.user_id == current_user.id
    ).first()

    if not resume:
        return {
            "error": "Resume not found"
        }

    # --------------------------------------------------
    # 2. Check Job Description ownership
    # --------------------------------------------------

    jd = db.query(JobDescription.id).filter(
        JobDescription.id == jd_id,
        JobDescription.user_id == current_user.id
    ).first()

    if not jd:
        return {
            "error": "Job description not found"
        }

    # --------------------------------------------------
    # 3. Create unique cache key
    # --------------------------------------------------

    normalized_question = question.strip().lower()

    cache_key = (
        f"chat:"
        f"user:{current_user.id}:"
        f"resume:{resume_id}:"
        f"jd:{jd_id}:"
        f"question:{normalized_question}"
    )

    # --------------------------------------------------
    # 4. Check Redis cache
    # --------------------------------------------------

    cached_answer = redis_client.get(cache_key)

    if cached_answer:

        return {
            "resume_id": resume_id,
            "jd_id": jd_id,
            "question": question,
            "answer": cached_answer,
            "cached": True
        }

    # --------------------------------------------------
    # 5. Retrieve relevant chunks
    # --------------------------------------------------

    results = retrieve_resume_and_jd(
        query=question,
        resume_id=resume_id,
        jd_id=jd_id,
        top_k=3
    )

    # --------------------------------------------------
    # 6. Build combined context
    # --------------------------------------------------

    context = build_context(results)

    # --------------------------------------------------
    # 7. Generate grounded answer
    # --------------------------------------------------

    answer = generate_grounded_answer(
        query=question,
        context=context
    )

    # --------------------------------------------------
    # 8. Store answer in Redis
    # --------------------------------------------------

    redis_client.setex(
        cache_key,
        3600,
        answer
    )

    # --------------------------------------------------
    # 9. Return response
    # --------------------------------------------------

    return {
        "resume_id": resume_id,
        "jd_id": jd_id,
        "question": question,
        "answer": answer,
        "cached": False
    }
