def detect_missing_skills(resume_skills, jd_skills):
    """
    Find skills required by the JD that are not present in the resume.
    """

    resume_set = {
        skill.strip().lower()
        for skill in resume_skills
    }

    jd_set = {
        skill.strip().lower()
        for skill in jd_skills
    }

    missing_skills = jd_set - resume_set

    return sorted(missing_skills)
