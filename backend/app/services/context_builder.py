MAX_CONTEXT_CHARS = 6000


def build_context(results: dict) -> str:

    context_parts = []

    # -------------------------
    # Resume evidence
    # -------------------------

    # Accept either combined results or direct resume retrieval results.
    if "resume" in results or "jd" in results:
        resume_results = results.get("resume", {})
    else:
        resume_results = results

    resume_documents = resume_results.get("documents", [[]])[0]
    resume_metadatas = resume_results.get("metadatas", [[]])[0]

    context_parts.append("===== RESUME EVIDENCE =====")

    for i, (document, metadata) in enumerate(
        zip(resume_documents, resume_metadatas)
    ):

        section = metadata.get("section", "UNKNOWN")

        context_parts.append(
            f"""
--- RESUME CHUNK {i + 1} ---
Section: {section}

{document}
"""
        )

    # -------------------------
    # Job description evidence
    # -------------------------

    jd_results = results.get("jd", {})

    jd_documents = jd_results.get("documents", [[]])[0]
    jd_metadatas = jd_results.get("metadatas", [[]])[0]

    context_parts.append("\n===== JOB DESCRIPTION EVIDENCE =====")

    for i, (document, metadata) in enumerate(
        zip(jd_documents, jd_metadatas)
    ):

        section = metadata.get("section", "UNKNOWN")

        context_parts.append(
            f"""
--- JOB DESCRIPTION CHUNK {i + 1} ---
Section: {section}

{document}
"""
        )

    context = "\n".join(context_parts)

    # -------------------------
    # Performance optimization
    # -------------------------

    if len(context) > MAX_CONTEXT_CHARS:
        context = context[:MAX_CONTEXT_CHARS]

    return context
