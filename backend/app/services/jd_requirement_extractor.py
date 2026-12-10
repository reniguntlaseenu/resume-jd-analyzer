import re


def extract_section(text: str, start_heading: str, end_headings: list[str]) -> str:

    pattern = re.escape(start_heading)

    match = re.search(
        pattern,
        text,
        re.IGNORECASE
    )

    if not match:
        return ""

    start = match.end()

    end = len(text)

    for heading in end_headings:

        next_match = re.search(
            re.escape(heading),
            text[start:],
            re.IGNORECASE
        )

        if next_match:
            possible_end = start + next_match.start()

            if possible_end < end:
                end = possible_end

    return text[start:end].strip()


def extract_jd_requirements(text: str) -> dict:

    required_skills = extract_section(
        text,
        "Required Skills",
        [
            "Preferred Qualifications",
            "Key Competencies",
            "What We Offer"
        ]
    )

    preferred_skills = extract_section(
        text,
        "Preferred Qualifications",
        [
            "Key Competencies",
            "What We Offer"
        ]
    )

    education = extract_section(
        text,
        "Educational Qualifications",
        [
            "Required Skills",
            "Preferred Qualifications"
        ]
    )

    experience = extract_section(
        text,
        "Experience",
        [
            "Reporting To",
            "About the Role"
        ]
    )

    responsibilities = extract_section(
        text,
        "Key Responsibilities",
        [
            "Educational Qualifications"
        ]
    )

    return {
        "required_skills": required_skills,
        "preferred_skills": preferred_skills,
        "education": education,
        "experience": experience,
        "responsibilities": responsibilities
    }
