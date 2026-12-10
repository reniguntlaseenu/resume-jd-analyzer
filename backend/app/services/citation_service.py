def create_citation(result: dict) -> dict:

    metadata = result.get("metadata", {})
    document = result.get("document", "")

    citation = {
        "source": metadata.get("source", "resume.pdf"),
        "document_type": metadata.get("document_type", "unknown"),
        "resume_id": metadata.get("resume_id"),
        "section": metadata.get("section", "unknown"),
        "chunk_index": metadata.get("chunk_index"),
        "evidence": document
    }

    return citation
