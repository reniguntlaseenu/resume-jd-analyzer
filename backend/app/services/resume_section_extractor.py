import re


SECTION_NAMES = [
    "PROFESSIONAL SUMMARY",
    "TECHNICAL SKILLS",
    "PROJECTS",
    "INTERNSHIP EXPERIENCE",
    "EDUCATION",
    "CERTIFICATIONS",
    "ADDITIONAL INFORMATION"
]


def extract_resume_sections(text: str) -> dict:

    sections = {}

    pattern = r"(?m)^\s*(" + "|".join(
        re.escape(section)
        for section in SECTION_NAMES
    ) + r")\s*$"

    matches = list(
        re.finditer(
            pattern,
            text,
            re.IGNORECASE
        )
    )

    for i, match in enumerate(matches):

        section_name = match.group(1).upper()

        start = match.end()

        if i + 1 < len(matches):
            end = matches[i + 1].start()
        else:
            end = len(text)

        section_content = text[start:end].strip()

        sections[section_name] = section_content

    return sections
