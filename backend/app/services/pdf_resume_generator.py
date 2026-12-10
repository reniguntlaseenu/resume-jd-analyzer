from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)
from reportlab.lib.colors import black
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
import os
import re


def generate_resume_pdf(
    resume_text: str,
    output_path: str
):

    os.makedirs(
        os.path.dirname(output_path),
        exist_ok=True
    )

    document = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        rightMargin=45,
        leftMargin=45,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ResumeTitle",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=16,
        leading=20,
        alignment=TA_CENTER,
        textColor=black,
        spaceAfter=8
    )

    section_style = ParagraphStyle(
        "Section",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=11,
        leading=14,
        textColor=black,
        spaceBefore=8,
        spaceAfter=4
    )

    body_style = ParagraphStyle(
        "Body",
        parent=styles["BodyText"],
        fontName="Helvetica",
        fontSize=9.5,
        leading=13,
        textColor=black,
        spaceAfter=3
    )

    bullet_style = ParagraphStyle(
        "Bullet",
        parent=body_style,
        leftIndent=12,
        firstLineIndent=-8,
        bulletIndent=0,
        spaceAfter=3
    )

    story = []

    lines = resume_text.splitlines()

    section_names = {
        "SUMMARY",
        "PROFESSIONAL SUMMARY",
        "OBJECTIVE",
        "TECHNICAL SKILLS",
        "SKILLS",
        "EXPERIENCE",
        "WORK EXPERIENCE",
        "INTERNSHIP EXPERIENCE",
        "PROJECTS",
        "EDUCATION",
        "CERTIFICATIONS",
        "ACHIEVEMENTS",
        "COURSEWORK",
        "RESEARCH"
    }

    first_content = True

    for raw_line in lines:

        line = raw_line.strip()

        if not line:
            story.append(Spacer(1, 4))
            continue

        escaped = (
            line
            .replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
        )

        upper = line.upper().strip()

        # First non-empty line as resume name
        if first_content:

            story.append(
                Paragraph(
                    escaped,
                    title_style
                )
            )

            first_content = False
            continue

        # Section heading
        if upper in section_names:

            story.append(
                Paragraph(
                    escaped,
                    section_style
                )
            )

            continue

        # Bullet point
        if (
            line.startswith("-")
            or line.startswith("•")
            or line.startswith("*")
        ):

            bullet_text = re.sub(
                r"^[-•*]\s*",
                "",
                escaped
            )

            story.append(
                Paragraph(
                    f"• {bullet_text}",
                    bullet_style
                )
            )

        else:

            story.append(
                Paragraph(
                    escaped,
                    body_style
                )
            )

    document.build(story)

    return output_path
