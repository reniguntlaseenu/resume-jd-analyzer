from datetime import datetime

from sqlalchemy import DateTime,ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base


class JobDescription(Base):
    __tablename__ = "job_descriptions"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )
    user_id :Mapped[int] = mapped_column(
	ForeignKey("users.id"),
	nullable=True,
	index=True
    )
    filename: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    text: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )
