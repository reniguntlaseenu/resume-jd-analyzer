from app.database.base import Base
from app.database.connection import engine

from app.models.user import User
from app.models.resume import Resume
from app.models.job_description import JobDescription
from app.models.analysis import Analysis
from app.models.resume_version import ResumeVersion


Base.metadata.create_all(bind=engine)

print("Database tables created successfully!")
