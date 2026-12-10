import numpy as np

from app.services.embedding_service import generate_embeddings


SIMILARITY_THRESHOLD = 0.65


# Common abbreviations / equivalent skill names
SKILL_ALIASES = {
    "cnn": "convolutional neural networks",
    "convolutional neural network": "convolutional neural networks",

    "eda": "exploratory data analysis",

    "ai/ml": "artificial intelligence",
    "ai ml": "artificial intelligence",

    "ml": "machine learning",

    "ds": "data science",

    "db": "database management",

    "os": "operating systems",

    "cn": "computer networks",
}


def normalize_skill(skill: str) -> str:
    """
    Normalize a skill name so that common abbreviations
    and equivalent names can be compared.
    """

    skill = skill.strip().lower()

    return SKILL_ALIASES.get(skill, skill)


def match_skills(resume_skills, jd_skills):
    """
    Match resume skills against JD skills using:

    1. Exact matching
    2. Alias normalization
    3. Semantic similarity
    """

    # --------------------------------
    # Create normalized skill maps
    # --------------------------------

    resume_normalized = {}

    for skill in resume_skills:

        original = skill.strip()

        normalized = normalize_skill(original)

        resume_normalized[normalized] = original


    jd_normalized = {}

    for skill in jd_skills:

        original = skill.strip()

        normalized = normalize_skill(original)

        jd_normalized[normalized] = original


    # --------------------------------
    # Exact / normalized matching
    # --------------------------------

    exact_matches = (
        set(resume_normalized)
        .intersection(set(jd_normalized))
    )

    matched_resume = set(exact_matches)

    matched_jd = set(exact_matches)


    # --------------------------------
    # Remaining skills
    # --------------------------------

    unmatched_resume = [
        skill
        for skill in resume_normalized
        if skill not in matched_resume
    ]

    unmatched_jd = [
        skill
        for skill in jd_normalized
        if skill not in matched_jd
    ]


    # --------------------------------
    # Semantic matching
    # --------------------------------

    semantic_resume_matches = set()
    semantic_jd_matches = set()

    if unmatched_resume and unmatched_jd:

        resume_vectors = np.array(
            generate_embeddings(unmatched_resume)
        )

        jd_vectors = np.array(
            generate_embeddings(unmatched_jd)
        )

        # Normalize vectors
        resume_norms = np.linalg.norm(
            resume_vectors,
            axis=1,
            keepdims=True
        )

        jd_norms = np.linalg.norm(
            jd_vectors,
            axis=1,
            keepdims=True
        )

        resume_vectors = (
            resume_vectors / resume_norms
        )

        jd_vectors = (
            jd_vectors / jd_norms
        )

        # --------------------------------
        # Cosine similarity
        # --------------------------------

        similarity_matrix = np.dot(
            resume_vectors,
            jd_vectors.T
        )


        # --------------------------------
        # Find best semantic match
        # --------------------------------

        for i, resume_skill in enumerate(
            unmatched_resume
        ):

            best_jd_index = np.argmax(
                similarity_matrix[i]
            )

            similarity = similarity_matrix[
                i,
                best_jd_index
            ]

            jd_skill = unmatched_jd[
                best_jd_index
            ]


            if similarity >= SIMILARITY_THRESHOLD:

                # Prevent one JD skill from matching
                # multiple resume skills
                if jd_skill in semantic_jd_matches:
                    continue

                semantic_resume_matches.add(
                    resume_skill
                )

                semantic_jd_matches.add(
                    jd_skill
                )

                print(
                    f"Semantic match: "
                    f"{resume_skill} → {jd_skill} "
                    f"(score={similarity:.2f})"
                )


    # --------------------------------
    # Combine matches
    # --------------------------------

    all_resume_matches = (
        matched_resume
        | semantic_resume_matches
    )

    all_jd_matches = (
        matched_jd
        | semantic_jd_matches
    )


    # --------------------------------
    # Missing JD skills
    # --------------------------------

    missing = (
        set(jd_normalized)
        - all_jd_matches
    )


    # --------------------------------
    # Extra resume skills
    # --------------------------------

    extra = (
        set(resume_normalized)
        - all_resume_matches
    )


    # --------------------------------
    # Return original skill names
    # --------------------------------

    return {

        "matched": sorted(
            resume_normalized[skill]
            for skill in all_resume_matches
        ),

        "missing": sorted(
            jd_normalized[skill]
            for skill in missing
        ),

        "extra": sorted(
            resume_normalized[skill]
            for skill in extra
        )
    }
