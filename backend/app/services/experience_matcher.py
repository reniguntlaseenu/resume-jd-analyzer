import re


def extract_years_from_jd(jd_text: str):
    """
    Extract an experience range such as 0-5 years from the JD.
    """

    pattern = r"(\d+)\s*[-–]\s*(\d+)\s*years?"

    match = re.search(pattern, jd_text.lower())

    if match:
        min_years = int(match.group(1))
        max_years = int(match.group(2))

        return {
            "min_years": min_years,
            "max_years": max_years
        }

    return None


def estimate_resume_experience(resume_text: str):
    """
    Basic experience detection from the resume.
    """

    text = resume_text.lower()

    if "intern" in text or "internship" in text:
        return {
            "experience_type": "internship",
            "estimated_years": 0
        }

    return {
        "experience_type": "fresher",
        "estimated_years": 0
    }


def match_experience(resume_text: str, jd_text: str):

    jd_experience = extract_years_from_jd(jd_text)

    resume_experience = estimate_resume_experience(resume_text)

    if jd_experience is None:
        return {
            "status": "unknown",
            "message": "Could not determine JD experience requirement."
        }

    required_min = jd_experience["min_years"]
    required_max = jd_experience["max_years"]

    candidate_years = resume_experience["estimated_years"]

    if required_min <= candidate_years <= required_max:
        status = "match"
    else:
        status = "does_not_match"

    return {
        "status": status,
        "required_min_years": required_min,
        "required_max_years": required_max,
        "candidate_experience_type": resume_experience["experience_type"],
        "candidate_estimated_years": candidate_years
    }
