from app.models.analysis import Analysis
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.connection import SessionLocal
from app.services.analysis_service import analyze_resume
from app.models.user import User
from app.services.auth_dependency import get_current_user

router = APIRouter(
    prefix="/analysis",
    tags=["Analysis"]
)


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


@router.post("/")
def create_analysis(
    resume_id: int,
    jd_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    result = analyze_resume(
        db=db,
        resume_id=resume_id,
        jd_id=jd_id,
	user_id=current_user.id
 )

    if "error" in result:
        raise HTTPException(
            status_code=404,
            detail=result["error"]
        )

    return result

@router.get("/{analysis_id}")
def get_analysis(
    analysis_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    analysis = db.query(Analysis).filter(
        Analysis.id == analysis_id,
        Analysis.user_id == current_user.id
    ).first()

    if not analysis:
        raise HTTPException(
            status_code=404,
            detail="Analysis not found"
        )

    return {
        "analysis_id": analysis.id,
        "resume_id": analysis.resume_id,
        "jd_id": analysis.job_description_id,
        "original_score": analysis.original_score,
        "optimized_score": analysis.optimized_score,
        "matching_skills": (
            analysis.matching_skills.split(", ")
            if analysis.matching_skills else []
        ),
        "missing_skills": (
            analysis.missing_skills.split(", ")
            if analysis.missing_skills else []
        ),
        "recommendations": analysis.recommendations,
        "optimized_resume": analysis.optimized_resume,
        "created_at": analysis.created_at
    }
