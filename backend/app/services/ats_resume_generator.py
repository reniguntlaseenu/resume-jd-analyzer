import re


def generate_ats_resume(
    resume_text: str,
    jd_text: str,
    matching_skills: list[str],
    missing_skills: list[str]
):
    """
    Generate a safe, Python-only ATS resume fallback.

    Preserves the original resume instead of inventing
    information or claiming unsupported skills.
    """

    if not resume_text or not resume_text.strip():
        return {
            "resume": "",
            "ats_keywords_used": [],
            "skills_not_added_because_missing": list(missing_skills)
        }

    # Normalize whitespace without changing the candidate's claims.
    resume = resume_text.strip()
    resume = re.sub(r"\r\n?", "\n", resume)
    resume = re.sub(r"[ \t]+", " ", resume)
    resume = re.sub(r"\n{3,}", "\n\n", resume)

    # Report matching skills only when they occur in the original resume.
    keywords_used = []

    for skill in matching_skills:
        if re.search(
            r"(?<!\w)" + re.escape(skill) + r"(?!\w)",
            resume,
            flags=re.IGNORECASE
        ):
            keywords_used.append(skill)

    return {
        "resume": resume,
        "ats_keywords_used": keywords_used,
        "skills_not_added_because_missing": list(missing_skills)
    }
