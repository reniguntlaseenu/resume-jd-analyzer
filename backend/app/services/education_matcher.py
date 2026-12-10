import re


def extract_resume_education(resume_text: str):
    """
    Extract basic education information from the resume.
    """

    text = resume_text.lower()

    education = {
        "degree": None,
        "field": None
    }

    # Detect degree
    if "b.tech" in text or "bachelor of technology" in text:
        education["degree"] = "B.Tech"

    elif "b.e." in text or "bachelor of engineering" in text:
        education["degree"] = "B.E."

    elif "m.tech" in text or "master of technology" in text:
        education["degree"] = "M.Tech"

    elif "m.e." in text or "master of engineering" in text:
        education["degree"] = "M.E."

    elif "m.s." in text or "master of science" in text:
        education["degree"] = "M.S."

    # Detect field
    if "computer science" in text:
        education["field"] = "Computer Science"

    elif "information technology" in text:
        education["field"] = "Information Technology"

    elif "artificial intelligence" in text:
        education["field"] = "Artificial Intelligence"

    elif "data science" in text:
        education["field"] = "Data Science"

    return education


def extract_jd_education_requirements(jd_text: str):
    """
    Detect specific and general degree requirements from a JD.
    """

    text = jd_text.lower().replace("’", "'")

    degrees = []

    # Detect specific degree names
    if "b.e." in text or "b.e./b.tech" in text:
        degrees.append("B.E.")

    if "b.tech" in text or "b.e./b.tech" in text:
        degrees.append("B.Tech")

    if "m.e." in text:
        degrees.append("M.E.")

    if "m.tech" in text:
        degrees.append("M.Tech")

    if "m.s." in text or "master of science" in text:
        degrees.append("M.S.")

    # Recognize general Bachelor's requirements
    if re.search(r"\bbachelor'?s?\b", text):
        degrees.extend(["B.E.", "B.Tech"])

    # Recognize general Master's requirements
    if re.search(r"\bmaster'?s?\b", text):
        degrees.extend(["M.E.", "M.Tech", "M.S."])

    # Remove duplicates
    degrees = list(dict.fromkeys(degrees))

    fields = []

    possible_fields = [
        ("computer science", "Computer Science"),
        ("information technology", "Information Technology"),
        ("artificial intelligence", "Artificial Intelligence"),
        ("data science", "Data Science")
    ]

    for keyword, field in possible_fields:
        if keyword in text:
            fields.append(field)

    return {
        "degrees": degrees,
        "fields": fields
    }

def match_education(resume_text: str, jd_text: str):
    """
    Compare resume education with JD education requirements.
    """

    resume_education = extract_resume_education(resume_text)

    jd_requirements = extract_jd_education_requirements(jd_text)

    degree_match = (
        resume_education["degree"] in jd_requirements["degrees"]
        if resume_education["degree"]
        else False
    )

    field_match = (
        resume_education["field"] in jd_requirements["fields"]
        if resume_education["field"]
        else False
    )

    if degree_match and field_match:
        status = "match"

    elif degree_match or field_match:
        status = "partial_match"

    else:
        status = "does_not_match"

    return {
        "status": status,
        "resume_degree": resume_education["degree"],
        "resume_field": resume_education["field"],
        "required_degrees": jd_requirements["degrees"],
        "required_fields": jd_requirements["fields"]
    }
