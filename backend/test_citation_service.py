from app.services.citation_service import create_citation


result = {
    "document": """
    Programming Languages: Python, SQL

    Machine Learning: Supervised Learning,
    Classification, Predictive Modeling
    """,

    "metadata": {
        "resume_id": "1",
        "section": "TECHNICAL SKILLS",
        "chunk_index": "0",
        "document_type": "resume",
        "source": "resume_pdf"
    }
}


citation = create_citation(result)


print("\n========== CITATION / EVIDENCE ==========\n")

print("Source:", citation["source"])
print("Document type:", citation["document_type"])
print("Resume ID:", citation["resume_id"])
print("Section:", citation["section"])
print("Chunk:", citation["chunk_index"])

print("\nEvidence:")
print(citation["evidence"])
