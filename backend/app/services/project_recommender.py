
import re


PROJECT_IDEAS = {
    "python": {
        "name": "Python Automation Toolkit",
        "skills": ["Python", "file handling", "automation"],
        "description": "Build scripts that automate repetitive file and data-processing tasks.",
    },
    "sql": {
        "name": "Business Data Analytics Dashboard",
        "skills": ["SQL", "data analysis", "database design"],
        "description": "Analyze a dataset using SQL queries and present useful business insights.",
    },
    "machine learning": {
        "name": "Machine Learning Prediction System",
        "skills": ["Python", "scikit-learn", "model evaluation"],
        "description": "Train and evaluate a prediction model on a suitable public dataset.",
    },
    "deep learning": {
        "name": "Deep Learning Image Classifier",
        "skills": ["Python", "TensorFlow/Keras", "CNNs"],
        "description": "Train a neural network to classify images and evaluate its performance.",
    },
    "fastapi": {
        "name": "ML Model Prediction API",
        "skills": ["FastAPI", "Python", "REST APIs"],
        "description": "Expose a trained machine-learning model through API endpoints.",
    },
    "docker": {
        "name": "Containerized ML Application",
        "skills": ["Docker", "Python", "deployment"],
        "description": "Package a machine-learning application and its dependencies in Docker.",
    },
    "postgresql": {
        "name": "Database-Backed Analytics Application",
        "skills": ["PostgreSQL", "SQL", "Python"],
        "description": "Build an application that stores and analyzes structured data.",
    },
    "rag": {
        "name": "Document Question-Answering System",
        "skills": ["RAG", "embeddings", "vector databases"],
        "description": "Build a system that retrieves relevant document passages and answers questions using them.",
    },
    "cloud": {
        "name": "Cloud-Deployed ML Application",
        "skills": ["cloud deployment", "APIs", "monitoring"],
        "description": "Deploy an application to a cloud platform and document how it is monitored.",
    },
}


def recommend_projects(
    resume_text: str,
    jd_text: str,
    missing_skills: list[str]
) -> str:
    """
    Recommend practical projects based on missing skills.
    Uses predefined Python rules instead of an LLM.
    """

    if not missing_skills:
        return (
            "No missing skills were provided. Review the job description "
            "for advanced requirements and choose a project that extends "
            "your existing experience."
        )

    resume_lower = resume_text.lower()
    jd_lower = jd_text.lower()

    # Identify likely existing project titles to reduce duplication.
    existing_projects = set()
    in_projects_section = False

    for line in resume_text.splitlines():
        stripped = line.strip()
        lower = stripped.lower()

        if re.search(r"^\s*(projects|personal projects|academic projects)\s*:?\s*$", lower):
            in_projects_section = True
            continue

        if in_projects_section and re.search(
            r"^\s*(education|experience|internships|certifications|skills)\s*:?\s*$",
            lower
        ):
            in_projects_section = False

        if in_projects_section and stripped:
            existing_projects.add(lower)

    recommendations = []

    for skill in missing_skills:
        skill_lower = skill.lower().strip()

        # Find the closest predefined skill category.
        idea = PROJECT_IDEAS.get(skill_lower)

        if idea is None:
            for category, candidate in PROJECT_IDEAS.items():
                if category in skill_lower or skill_lower in category:
                    idea = candidate
                    break

        if idea is None:
            continue

        # Skip project ideas that appear to duplicate existing project titles.
        if any(
            idea["name"].lower() in project
            or project in idea["name"].lower()
            for project in existing_projects
            if len(project) > 5
        ):
            continue

        if any(item["name"] == idea["name"] for item in recommendations):
            continue

        # Prefer ideas that address skills explicitly mentioned in the JD.
        jd_relevance = sum(
            1 for item_skill in idea["skills"]
            if item_skill.lower() in jd_lower
        )

        recommendations.append({
            **idea,
            "priority": jd_relevance,
        })

        if len(recommendations) == 3:
            break

    recommendations.sort(key=lambda item: item["priority"], reverse=True)

    if not recommendations:
        return (
            "No predefined project matched the supplied missing skills. "
            "Choose a practical project that demonstrates these skills: "
            + ", ".join(missing_skills[:10])
        )

    output = ["Recommended projects to help develop missing skills:\n"]

    for index, project in enumerate(recommendations, start=1):
        output.append(
            f"{index}. {project['name']}\n"
            f"   Skills demonstrated: {', '.join(project['skills'])}\n"
            f"   Why it may help: Develops practical experience relevant "
            f"to the job requirements.\n"
            f"   Description: {project['description']}\n"
        )

    output.append(
        "Note: These are suggestions for future projects, not claims "
        "that you have already completed them."
    )

    return "\n".join(output)
