from sqlalchemy.orm import Session

from app.models.resume import Resume


def save_resume(
    db: Session,
    filename: str,
    text: str,
    user_id:int
) -> Resume:

    resume = Resume(
        filename=filename,
        text=text,
	user_id=user_id
    )

    db.add(resume)
    db.commit()
    db.refresh(resume)

    return resume
