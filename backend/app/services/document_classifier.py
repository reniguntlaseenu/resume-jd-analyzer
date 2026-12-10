
import re


def classify_document(text: str) -> str:
    """Classify text as resume, job_description, or unknown."""
    if not text or not text.strip():
        return "unknown"

    text = text.lower()

    jd_patterns = [
        r"\bkey responsibilities\b",
        r"\babout the role\b",
        r"\brequired qualifications\b",
        r"\bpreferred skills\b",
        r"\bwhat you will learn\b",
        r"\bwhat we offer\b",
        r"\bhow to apply\b",
        r"\breports to\b",
        r"\bstipend\b",
        r"\bwe are looking for\b",
        r"\bjob duties\b",
        r"\bjob description\b",
        r"\bresponsibilities\b",
        r"\brequirements\b",
    ]

    resume_patterns = [
        r"\bprofessional summary\b",
        r"\bwork experience\b",
        r"\bemployment history\b",
        r"\bachievements\b",
        r"\bcareer objective\b",
        r"\bpersonal information\b",
        r"\bcurriculum vitae\b",
        r"\btechnical skills\b",
        r"\bprojects\b",
        r"\beducation\b",
        r"\bcertifications\b",
        r"\bacademic qualifications\b",
        r"\bprofessional experience\b",
    ]

    jd_score = sum(bool(re.search(p, text)) for p in jd_patterns)
    resume_score = sum(bool(re.search(p, text)) for p in resume_patterns)

    if jd_score >= 2 and jd_score > resume_score:
        return "job_description"

    if resume_score >= 2 and resume_score > jd_score:
        return "resume"

    return "unknown"
