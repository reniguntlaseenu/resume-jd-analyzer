from datetime import datetime

from sqlalchemy import DateTime, Float, ForeignKey, Integer, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base


class Analysis(Base):
    __tablename__ = "analyses"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )
    user_id: Mapped[int] = mapped_column(
	ForeignKey("users.id"),
	nullable=True,
	index=True
	)
    resume_id: Mapped[int] = mapped_column(
        ForeignKey("resumes.id"),
        nullable=False
    )

    job_description_id: Mapped[int] = mapped_column(
        ForeignKey("job_descriptions.id"),
        nullable=False
    )

    original_score: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    optimized_score: Mapped[float] = mapped_column(
        Float,
        nullable=True
    )

    matching_skills: Mapped[str] = mapped_column(
        Text,
        nullable=True
    )

    missing_skills: Mapped[str] = mapped_column(
        Text,
        nullable=True
    )

    recommendations: Mapped[str] = mapped_column(
        Text,
        nullable=True
    )

    optimized_resume: Mapped[str] = mapped_column(
        Text,
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )
