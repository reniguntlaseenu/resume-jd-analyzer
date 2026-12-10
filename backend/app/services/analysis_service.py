import os

from sqlalchemy.orm import Session
from app.services.education_matcher import match_education
from app.services.match_scorer import calculate_match_score
from app.services.experience_matcher import match_experience
from app.services.keyword_matcher import match_keywords
from app.models.analysis import Analysis
from app.models.resume import Resume
from app.models.job_description import JobDescription

from app.services.skill_extractor import extract_skills
from app.services.skill_matcher import match_skills
from app.services.match_scorer import calculate_match_score
from app.services.resume_improver import generate_resume_analysis
from app.services.pdf_resume_generator import generate_resume_pdf

from app.utils.logger import logger


def analyze_resume(
    db: Session,
    resume_id: int,
    jd_id: int,
    user_id: int
):

    # --------------------------------------------------
    # 1. Get Resume
    # --------------------------------------------------

    logger.info(
        "Fetching resume %s for user %s",
        resume_id,
        user_id
    )

    resume = db.query(Resume).filter(
        Resume.id == resume_id,
        Resume.user_id == user_id
    ).first()

    if not resume:

        logger.warning(
            "Resume %s not found for user %s",
            resume_id,
            user_id
        )

        return {
            "error": "Resume not found"
        }

    logger.info(
        "Resume %s found for user %s",
        resume_id,
        user_id
    )

    # --------------------------------------------------
    # 2. Get Job Description
    # --------------------------------------------------

    logger.info(
        "Fetching JD %s for user %s",
        jd_id,
        user_id
    )

    jd = db.query(JobDescription).filter(
        JobDescription.id == jd_id,
        JobDescription.user_id == user_id
    ).first()

    if not jd:

        logger.warning(
            "Job description %s not found for user %s",
            jd_id,
            user_id
        )

        return {
            "error": "Job description not found"
        }

    logger.info(
        "Job description %s found for user %s",
        jd_id,
        user_id
    )

    # --------------------------------------------------
    # 3. Extract Resume Skills
    # --------------------------------------------------

    logger.info(
        "Extracting resume skills for resume %s",
        resume_id
    )

    resume_skills = extract_skills(resume.text)

    logger.info(
        "Resume skills extracted: %s",
        resume_skills
    )

    # --------------------------------------------------
    # 4. Extract JD Skills
    # --------------------------------------------------

    logger.info(
        "Extracting JD skills for JD %s",
        jd_id
    )

    jd_skills = extract_skills(jd.text)

    logger.info(
        "JD skills extracted: %s",
        jd_skills
    )

    # --------------------------------------------------
    # 5. Match Skills
    # --------------------------------------------------

    logger.info("Matching resume skills with JD skills")

    skill_result = match_skills(
        resume_skills,
        jd_skills
    )

    matching_skills = skill_result.get(
        "matched",
        []
    )

    missing_skills = skill_result.get(
        "missing",
        []
    )

    extra_skills = skill_result.get(
        "extra",
        []
    )

    logger.info(
        "Matching skills: %s",
        matching_skills
    )

    logger.info(
        "Missing skills: %s",
        missing_skills
    )

    logger.info(
        "Extra skills: %s",
        extra_skills
    )

    # --------------------------------------------------
    # 6. Calculate Original Score
    # --------------------------------------------------

    logger.info(
        "Calculating original match score"
    )

    keyword_result = match_keywords(
    resume.text,
    jd.text
    )

    logger.info(
    "Matched keywords: %s",
    keyword_result["matched"]
    )

    logger.info(
    "Missing keywords: %s",
    keyword_result["missing"]
    )

    experience_result = match_experience(
    resume.text,
    jd.text
)

    logger.info(
    "Experience match result: %s",
    experience_result
)

    education_result = match_education(
    resume.text,
    jd.text
)

    logger.info(
    "Education match result: %s",
    education_result
)

    score = calculate_match_score(
        skill_result,
        keyword_result,
        experience_result,
        education_result
    )

    original_score = score["final_match_score"]

    logger.info(
        "Original match score: %s",
        original_score
    )

    # --------------------------------------------------
    # 7. Generate AI Recommendations + ATS Resume
    # --------------------------------------------------

    logger.info(
        "Generating AI resume recommendations for resume %s",
        resume_id
    )

    try:

        ai_result = generate_resume_analysis(
            resume_text=resume.text,
            jd_text=jd.text,
            matching_skills=matching_skills,
            missing_skills=missing_skills
        )

        recommendations_list = ai_result.get(
            "recommendations",
            []
        )

        optimized_resume = ai_result.get(
            "resume",
            ""
        )

        ats_keywords_used = ai_result.get(
            "ats_keywords_used",
            []
        )

        skills_not_added_because_missing = ai_result.get(
            "skills_not_added_because_missing",
            []
        )

        logger.info(
            "AI resume generation completed successfully"
        )

    except Exception as e:

        logger.error(
            "AI resume generation error: %s",
            e
        )

        recommendations_list = []

        optimized_resume = ""

        ats_keywords_used = []

        skills_not_added_because_missing = []

    # --------------------------------------------------
    # 8. Convert Recommendations to Text
    # --------------------------------------------------

    recommendations = "\n".join(
        f"• {item}"
        for item in recommendations_list
    )

    # --------------------------------------------------
    # 9. Generate PDF
    # --------------------------------------------------

    pdf_path = None

    if optimized_resume.strip():

        logger.info(
            "Generating ATS resume PDF"
        )

        pdf_directory = "generated_resumes"

        os.makedirs(
            pdf_directory,
            exist_ok=True
        )

        pdf_filename = (
            f"resume_{resume_id}_{jd_id}.pdf"
        )

        pdf_path = os.path.join(
            pdf_directory,
            pdf_filename
        )

        try:

            generate_resume_pdf(
                optimized_resume,
                pdf_path
            )

            logger.info(
                "PDF generated successfully: %s",
                pdf_path
            )

        except Exception as e:

            logger.error(
                "PDF generation error: %s",
                e
            )

            pdf_path = None

    else:

        logger.warning(
            "ATS resume was empty. PDF not generated."
        )
    
    # --------------------------------------------------
    # 10. Calculate REAL Optimized Score
    # --------------------------------------------------

    optimized_score = original_score
    optimized_score_details = None

    if optimized_resume.strip():
        logger.info("Calculating optimized resume match score")

        try:
            optimized_skills = extract_skills(optimized_resume)

            optimized_skill_result = match_skills(
                optimized_skills,
                jd_skills
            )

            optimized_keyword_result = match_keywords(
                optimized_resume,
                jd.text
            )

            optimized_experience_result = match_experience(
                optimized_resume,
                jd.text
            )

            optimized_education_result = match_education(
                optimized_resume,
                jd.text
            )

            optimized_score_details = calculate_match_score(
                optimized_skill_result,
                optimized_keyword_result,
                optimized_experience_result,
                optimized_education_result
            )

            optimized_score = optimized_score_details[
                "final_match_score"
            ]

            logger.info(
                "Original score: %s | Optimized score: %s",
                original_score,
                optimized_score
            )

        except Exception as e:
            logger.exception(
                "Optimized resume scoring failed: %s",
                e
            )


    # --------------------------------------------------
    # 11. Save Analysis to PostgreSQL
    # --------------------------------------------------

    logger.info(
        "Saving analysis to database for user %s",
        user_id
    )

    analysis = Analysis(

        user_id=user_id,

        resume_id=resume_id,

        job_description_id=jd_id,

        original_score=original_score,

        optimized_score=optimized_score,

        matching_skills=", ".join(
            matching_skills
        ),

        missing_skills=", ".join(
            missing_skills
        ),

        recommendations=recommendations,

        optimized_resume=optimized_resume
    )

    db.add(analysis)

    db.commit()

    db.refresh(analysis)

    logger.info(
        "Analysis %s created successfully for user %s",
        analysis.id,
        user_id
    )

    # --------------------------------------------------
    # 12. Return Result
    # --------------------------------------------------

    return {

        "analysis_id": analysis.id,

        "resume_id": resume_id,

        "jd_id": jd_id,

        "resume_skills": resume_skills,

        "jd_skills": jd_skills,

        "matching_skills": matching_skills,

        "missing_skills": missing_skills,

        "extra_skills": extra_skills,

        "scores": score,
        "optimized_scores" : optimized_score_details,

        "original_score": original_score,

        "optimized_score": optimized_score,

        "recommendations": recommendations_list,

        "optimized_resume": optimized_resume,

        "ats_keywords_used": ats_keywords_used,

        "skills_not_added_because_missing":
            skills_not_added_because_missing,

        "pdf_path": pdf_path
    }
