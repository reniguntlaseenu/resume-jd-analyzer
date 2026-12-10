
import re


def extract_skill_from_question(query: str) -> str | None:
    patterns = [
        r"do i have (.+?) experience",
        r"do i have experience (?:with|in) (.+?)\??$",
        r"do i know (.+?)\??$",
        r"am i experienced in (.+?)\??$",
        r"do i have (.+?)\??$",
        r"do i know how to use (.+?)\??$",
    ]

    query_lower = query.lower().strip()

    for pattern in patterns:
        match = re.search(pattern, query_lower)
        if match:
            return match.group(1).strip().rstrip("?.")

    return None


def _get_section(context: str, section_name: str) -> str:
    """Return evidence belonging to a named context section."""
    marker = f"===== {section_name} ====="

    if marker not in context:
        return ""

    remaining = context.split(marker, 1)[1]

    # Stop at the next section marker, if one exists.
    next_section = re.search(r"===== .*? =====", remaining)
    if next_section:
        remaining = remaining[:next_section.start()]

    return remaining.strip()


def _contains_term(text: str, term: str) -> bool:
    """Match a term without matching it inside unrelated words."""
    term = term.strip().lower()

    if not term:
        return False

    pattern = r"(?<!\w)" + re.escape(term) + r"(?!\w)"
    return bool(re.search(pattern, text.lower()))


def generate_grounded_answer(query: str, context: str) -> str:
    """
    Generate a simple answer using retrieved evidence only.
    This function does not call an LLM.
    """
    if not context or not context.strip():
        return "Not enough evidence to determine this from the provided documents."

    resume_evidence = _get_section(context, "RESUME EVIDENCE")
    jd_evidence = _get_section(context, "JOB DESCRIPTION EVIDENCE")

    # Fall back to the full context if section markers are unavailable.
    if not resume_evidence and not jd_evidence:
        resume_evidence = context

    query_lower = query.lower().strip()
    skill = extract_skill_from_question(query)

    # Answer questions about a specific skill.
    if skill:
        present = _contains_term(resume_evidence, skill)

        if present:
            return (
                f"The retrieved resume evidence mentions '{skill}'. "
                "This confirms that the term appears in the available evidence, "
                "but does not by itself verify proficiency or work experience."
            )

        return (
            f"The retrieved resume evidence does not mention '{skill}'. "
            "This does not prove that you lack the skill; it means it was not "
            "found in the available evidence."
        )

    # Compare resume and JD evidence using overlapping terms.
    if any(word in query_lower for word in ("match", "matching", "compare", "gap", "missing skills")):
        if not resume_evidence or not jd_evidence:
            return "Not enough resume and job-description evidence is available to compare them."

        common_terms = [
            term for term in (
                "python", "sql", "java", "c++", "machine learning",
                "deep learning", "fastapi", "flask", "django",
                "postgresql", "mysql", "mongodb", "docker",
                "git", "github", "pandas", "numpy", "scikit-learn",
                "tensorflow", "pytorch", "opencv", "chromadb",
                "faiss", "rag", "nlp", "computer vision",
                "rest api", "statistics", "data analysis",
            )
            if _contains_term(jd_evidence, term)
        ]

        matched = [
            term for term in common_terms
            if _contains_term(resume_evidence, term)
        ]
        missing = [term for term in common_terms if term not in matched]

        if not common_terms:
            return (
                "I couldn't identify supported skills from the retrieved "
                "job-description evidence. A reliable comparison isn't available."
            )

        parts = [
            f"Among the recognized terms in the retrieved job-description evidence, "
            f"{len(matched)} of {len(common_terms)} also appear in the retrieved resume evidence."
        ]

        if matched:
            parts.append("Terms found in both: " + ", ".join(matched) + ".")

        if missing:
            parts.append("JD terms not found in the retrieved resume evidence: " + ", ".join(missing) + ".")

        parts.append(
            "This is a limited keyword comparison, not a complete ATS score or "
            "a verification of proficiency."
        )

        return " ".join(parts)

    # Answer questions about JD requirements.
    if any(word in query_lower for word in ("job description", "job requires", "required skills", "requirements")):
        if jd_evidence:
            return "Retrieved job-description evidence:\n" + jd_evidence[:1500]
        return "Not enough job-description evidence is available to answer that question."

    # Answer questions about resume content.
    if any(word in query_lower for word in ("my resume", "my experience", "my skills", "my projects")):
        if resume_evidence:
            return "Retrieved resume evidence:\n" + resume_evidence[:1500]
        return "Not enough resume evidence is available to answer that question."

    return (
        "I can answer basic questions about skills, resume evidence, job requirements, "
        "and keyword overlap using the retrieved text. For this question, the current "
        "rule-based system cannot generate a reliable answer. Try asking about a "
        "specific skill or whether the resume matches the job description."
    )
