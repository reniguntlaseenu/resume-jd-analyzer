
def generate_interview_questions(
    resume_text: str,
    jd_text: str,
    resume_skills: list,
    jd_skills: list
) -> str:
    """Generate interview practice questions without an LLM."""

    questions = ["INTERVIEW PREPARATION QUESTIONS", ""]

    # 3 questions based on skills already listed on the resume
    if resume_skills:
        for skill in resume_skills[:3]:
            questions.append(
                f"Technical question: Explain your understanding of {skill} "
                "and describe how you have used it in a project."
            )
    else:
        questions.append(
            "Technical question: Which technical skills can you demonstrate, "
            "and how have you practiced them?"
        )

    # 3 questions based on the job description
    if jd_skills:
        for skill in jd_skills[:3]:
            questions.append(
                f"Job-related question: How would you approach a task "
                f"that requires {skill}?"
            )
    else:
        questions.append(
            "Job-related question: How would you approach a technical "
            "problem relevant to this role?"
        )

    # 2 questions grounded in the resume's project or experience text
    resume_lower = resume_text.lower()
    if "project" in resume_lower:
        questions.append(
            "Project question: Explain one project from your resume, "
            "your contribution, and the result."
        )
    else:
        questions.append(
            "Experience question: Describe a technical task you have "
            "completed and what you learned."
        )

    if any(term in resume_lower for term in ("internship", "experience", "work")):
        questions.append(
            "Experience question: Describe a challenge from your experience "
            "and how you handled it."
        )
    else:
        questions.append(
            "Problem-solving question: Describe a difficult problem you "
            "solved while learning or building something."
        )

    # 2 behavioral questions
    questions.extend([
        "Behavioral question: Tell me about a time you received feedback "
        "and how you responded.",
        "Behavioral question: How do you prioritize tasks when working "
        "under a deadline?"
    ])

    return "\n".join(questions)
