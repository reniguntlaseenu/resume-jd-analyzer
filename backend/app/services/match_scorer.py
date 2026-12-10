def calculate_match_score(
    skill_result,
    keyword_result,
    experience_result,
    education_result
):
    """
    Calculate a weighted resume-JD match score.

    If experience is unknown, exclude that component and
    normalize the remaining weights proportionally.
    """

    weights = {
        "skill_score": 0.40,
        "keyword_score": 0.30,
        "experience_score": 0.15,
        "education_score": 0.15,
    }

    # Skill score
    matched_skills = len(skill_result.get("matched", []))
    missing_skills = len(skill_result.get("missing", []))
    total_skills = matched_skills + missing_skills

    skill_score = (
        matched_skills / total_skills * 100
        if total_skills else 0
    )

    # Keyword score
    matched_keywords = len(keyword_result.get("matched", []))
    missing_keywords = len(keyword_result.get("missing", []))
    total_keywords = matched_keywords + missing_keywords

    keyword_score = (
        matched_keywords / total_keywords * 100
        if total_keywords else 0
    )

    # Experience score
    experience_status = experience_result.get("status", "unknown")

    if experience_status == "match":
        experience_score = 100
    elif experience_status == "partial_match":
        experience_score = 50
    elif experience_status == "does_not_match":
        experience_score = 0
    else:
        experience_score = None

    # Education score
    education_status = education_result.get("status", "unknown")

    if education_status == "match":
        education_score = 100
    elif education_status == "partial_match":
        education_score = 50
    else:
        education_score = 0

    # Only include applicable components in the final score.
    scores = {
        "skill_score": skill_score,
        "keyword_score": keyword_score,
        "education_score": education_score,
    }

    if experience_score is not None:
        scores["experience_score"] = experience_score

    applicable_weight = sum(weights[name] for name in scores)

    final_score = sum(
        scores[name] * weights[name]
        for name in scores
    ) / applicable_weight

    return {
        "skill_score": round(skill_score, 2),
        "keyword_score": round(keyword_score, 2),
        "experience_score": (
            round(experience_score, 2)
            if experience_score is not None
            else None
        ),
        "education_score": round(education_score, 2),
        "final_match_score": round(final_score, 2),
    }
