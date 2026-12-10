
import re


def calculate_ats_score(
    skill_score: float,
    keyword_score: float,
    experience_score: float,
    education_score: float
) -> float:
    """Calculate ATS score using measurable resume/JD matching signals."""

    ats_score = (
        skill_score * 0.40
        + keyword_score * 0.30
        + experience_score * 0.15
        + education_score * 0.15
    )

    return round(ats_score, 2)


def generate_ats_suggestions(
    resume_text: str,
    jd_text: str,
    missing_skills: list,
    skill_score: float,
    keyword_score: float,
    experience_score: float,
    education_score: float
) -> dict:
    """Generate ATS recommendations using Python, without an LLM."""

    ats_score = calculate_ats_score(
        skill_score,
        keyword_score,
        experience_score,
        education_score
    )

    suggestions = []

    # 1. Missing skills
    if missing_skills:
        suggestions.append(
            "Review these job-description skills that were not found in "
            "the resume: " + ", ".join(map(str, missing_skills)) +
            ". Add a skill only if you genuinely possess it."
        )
    else:
        suggestions.append(
            "No missing skills were supplied to the optimizer. "
            "Verify that skill extraction covered the full resume and JD."
        )

    # 2. Keyword coverage
    if keyword_score < 70:
        suggestions.append(
            "Improve relevant keyword coverage by using accurate terminology "
            "from the job description where it truthfully describes your "
            "skills, projects, or experience."
        )

    # 3. Skills section
    if skill_score < 70:
        suggestions.append(
            "Make your relevant technical skills easy to find in a clearly "
            "labelled Skills section. Include only skills you can explain "
            "and demonstrate."
        )

    # 4. Experience and projects
    if experience_score < 70:
        suggestions.append(
            "Highlight relevant projects, internships, and practical work. "
            "For each project, explain your contribution, tools used, and "
            "verifiable outcome."
        )

    # 5. Education
    if education_score < 70:
        suggestions.append(
            "Make your degree, institution, graduation date, and relevant "
            "coursework clear when applicable to the role."
        )

    # 6. Resume summary
    if resume_text.strip():
        suggestions.append(
            "Consider a concise professional summary that connects your "
            "actual strengths and relevant projects to the role."
        )
    else:
        suggestions.append(
            "Resume text is empty. Check PDF text extraction before "
            "attempting optimization."
        )

    # 7. Formatting
    suggestions.append(
        "Use standard section headings, consistent dates, readable "
        "formatting, and simple bullet points. Avoid adding unsupported "
        "claims or changing your experience to match the JD."
    )

    return {
        "ats_score": ats_score,
        "suggestions": suggestions
    }
