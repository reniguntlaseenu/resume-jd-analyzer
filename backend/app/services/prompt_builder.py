def build_analysis_prompt(
    query: str,
    context: str
) -> str:

    prompt = f"""
You are an AI Resume and Job Description Analyzer.

Your task is to analyze a candidate's resume using
the retrieved resume context provided below.

IMPORTANT RULES:

1. Use only the information present in the provided context.
2. Do not invent skills, experience, education, projects,
   certifications, or achievements.
3. If information is not present, say "Not found in resume".
4. Clearly distinguish between information that is found
   and information that is missing.
5. Provide evidence from the retrieved resume sections.
6. Give a concise and factual answer.

USER QUESTION:

{query}


RETRIEVED RESUME CONTEXT:

{context}


TASK:

Answer the user's question using only the retrieved
resume context.
"""

    return prompt.strip()
