import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.resume import router as resume_router
from app.api.jd import router as jd_router
from app.api.analysis import router as analysis_router
from app.api import chat
from app.api.auth import router as auth_router
from app.api.chat import router as chat_router
from pathlib import Path
from fastapi.staticfiles import StaticFiles

app = FastAPI(
    title="Resume & Job Description Analyzer",
    description="AI-powered Resume and Job Description Analysis System",
    version="1.0.0"
)

BASE_DIR = Path(__file__).resolve().parent.parent

GENERATED_DIR = BASE_DIR / "generated_resumes"

GENERATED_DIR.mkdir(exist_ok=True)

app.mount(
    "/generated_resumes",
    StaticFiles(directory="generated_resumes"),
    name="generated_resumes"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[os.getenv("FRONTEND_URL", "http://localhost:3000")],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(resume_router)
app.include_router(jd_router)
app.include_router(analysis_router)
app.include_router(chat.router)
app.include_router(auth_router)

@app.get("/")
def root():
    return {
        "message": "Resume & JD Analyzer API is running"
    }
