from sqlalchemy.orm import Session

from app.models.job_description import JobDescription


def save_job_description(
    db: Session,
    filename: str,
    text: str,
    user_id: int
) -> JobDescription:

    jd = JobDescription(
        filename=filename,
        text=text,
	user_id=user_id
    )

    db.add(jd)
    db.commit()
    db.refresh(jd)

    return jd
