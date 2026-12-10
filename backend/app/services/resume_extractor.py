import re


SECTION_NAMES = [
    "PROFESSIONAL SUMMARY",
    "TECHNICAL SKILLS",
    "PROJECTS",
    "INTERNSHIP EXPERIENCE",
    "EXPERIENCE",
    "EDUCATION",
    "CERTIFICATIONS",
    "ADDITIONAL INFORMATION",
]


def extract_resume_sections(text: str) -> dict:
    """
    Extract major sections from resume text.
    """

    sections = {}

    lines = text.splitlines()

    current_section = None
    current_content = []

    for line in lines:
        clean_line = line.strip()

        if not clean_line:
            continue

        matched_section = None

        for section in SECTION_NAMES:
            if clean_line.upper() == section:
                matched_section = section
                break

        if matched_section:
            if current_section:
                sections[current_section] = "\n".join(
                    current_content
                ).strip()

            current_section = matched_section
            current_content = []

        elif current_section:
            current_content.append(clean_line)

    if current_section:
        sections[current_section] = "\n".join(
            current_content
        ).strip()

    return sections


def extract_resume_information(text: str) -> dict:
    """
    Create a structured representation of the resume.
    """

    sections = extract_resume_sections(text)

    return {
        "summary": sections.get("PROFESSIONAL SUMMARY", ""),
        "technical_skills": sections.get("TECHNICAL SKILLS", ""),
        "projects": sections.get("PROJECTS", ""),
        "experience": sections.get("INTERNSHIP EXPERIENCE", "")
        or sections.get("EXPERIENCE", ""),
        "education": sections.get("EDUCATION", ""),
        "certifications": sections.get("CERTIFICATIONS", ""),
        "additional_information": sections.get(
            "ADDITIONAL INFORMATION", ""
        ),
    }
