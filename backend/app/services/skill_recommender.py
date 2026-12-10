def recommend_missing_skills(
    resume_text: str,
    jd_text: str,
    missing_skills: list[str]
) -> str:
    """
    Provide rule-based learning recommendations without Ollama.
    """

    if not missing_skills:
        return "No missing skills were provided. Review the job requirements to identify further learning opportunities."

    jd_lower = jd_text.lower()
    recommendations = [
        "Missing Skills — Learning Recommendations",
        ""
    ]

    for skill in missing_skills[:10]:
        skill_lower = skill.lower()

        # Higher priority when the JD explicitly emphasizes the skill.
        if any(term in jd_lower for term in [
            "required", "must have", "essential", "mandatory"
        ]) and skill_lower in jd_lower:
            priority = "High"
        elif skill_lower in jd_lower:
            priority = "Medium"
        else:
            priority = "Low"

        recommendations.extend([
            f"Skill: {skill}",
            f"Priority: {priority}",
            f"Why it matters: Review the job description to understand "
            f"how {skill} relates to the target role.",
            f"What to learn: Study the fundamentals of {skill}, "
            f"complete a small practical exercise, and build a project "
            f"if appropriate.",
            ""
        ])

    recommendations.append(
        "Note: These are general learning suggestions, not proof of skill proficiency."
    )

    return "\n".join(recommendations)
