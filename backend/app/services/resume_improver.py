
import re


def generate_resume_analysis(
    resume_text: str,
    jd_text: str,
    matching_skills: list[str],
    missing_skills: list[str]
):
    """
    Create an ATS-friendly resume using verified information
    from the candidate's existing resume.
    Never invent skills, education, or experience.
    """

    if not resume_text or not resume_text.strip():
        return {
            "recommendations": [
                "Upload a resume containing readable text."
            ],
            "resume": "",
            "ats_keywords_used": [],
            "skills_not_added_because_missing": list(missing_skills)
        }

    resume = resume_text.strip()

    # Normalize excessive whitespace without removing content.
    resume = re.sub(r"[ \t]+", " ", resume)
    resume = re.sub(r"\n{3,}", "\n\n", resume)

    # Only use skills already identified as matching.
    # These skills must come from the candidate's original resume.
    verified_skills = list(dict.fromkeys(matching_skills))

    recommendations = []

    if verified_skills:
        recommendations.append(
            "Highlight these verified, job-relevant skills: "
            + ", ".join(verified_skills)
        )

    if missing_skills:
        recommendations.append(
            "Develop and demonstrate these skills before claiming them: "
            + ", ".join(missing_skills)
        )

    # Build a visible role-aligned skills section.
    # This only highlights existing skills; it does not claim new ones.
    if verified_skills:
        skills_section = (
            "ROLE-ALIGNED TECHNICAL SKILLS\n"
            + ", ".join(verified_skills)
        )

        optimized_resume = (
            skills_section + "\n\n" + resume
        )
    else:
        optimized_resume = resume

    return {
        "recommendations": recommendations,
        "resume": optimized_resume,
        "ats_keywords_used": verified_skills,
        "skills_not_added_because_missing": list(missing_skills)
    }


def generate_resume_suggestions(
    resume_text: str,
    jd_text: str,
    missing_skills: list[str],
):
    """Generate resume suggestions without inventing candidate qualifications."""
    from app.services.skill_extractor import extract_skills

    resume_skills = extract_skills(resume_text or "")
    missing_normalized = {skill.strip().lower() for skill in missing_skills}

    matching_skills = [
        skill for skill in resume_skills
        if skill.strip().lower() not in missing_normalized
    ]

    return generate_resume_analysis(
        resume_text=resume_text,
        jd_text=jd_text,
        matching_skills=matching_skills,
        missing_skills=missing_skills,
    )


def generate_resume_suggestions(
    resume_text: str,
    jd_text: str,
    missing_skills: list[str],
):
    """Generate resume suggestions without inventing candidate qualifications."""
    from app.services.skill_extractor import extract_skills

    resume_skills = extract_skills(resume_text or "")
    missing_normalized = {skill.strip().lower() for skill in missing_skills}

    matching_skills = [
        skill for skill in resume_skills
        if skill.strip().lower() not in missing_normalized
    ]

    return generate_resume_analysis(
        resume_text=resume_text,
        jd_text=jd_text,
        matching_skills=matching_skills,
        missing_skills=missing_skills,
    )


def generate_resume_suggestions(
    resume_text: str,
    jd_text: str,
    missing_skills: list[str],
):
    """Generate resume suggestions without inventing candidate qualifications."""
    from app.services.skill_extractor import extract_skills

    resume_skills = extract_skills(resume_text or "")
    missing_normalized = {skill.strip().lower() for skill in missing_skills}

    matching_skills = [
        skill for skill in resume_skills
        if skill.strip().lower() not in missing_normalized
    ]

    return generate_resume_analysis(
        resume_text=resume_text,
        jd_text=jd_text,
        matching_skills=matching_skills,
        missing_skills=missing_skills,
    )
