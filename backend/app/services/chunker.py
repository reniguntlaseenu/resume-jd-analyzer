def chunk_text(
    text: str,
    chunk_size: int = 500,
    overlap: int = 100
) -> list[str]:

    if not text:
        return []

    chunks = []

    start = 0

    while start < len(text):

        end = start + chunk_size

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start = end - overlap

    return chunks


def chunk_sections(
    sections: dict,
    chunk_size: int = 500,
    overlap: int = 100
) -> list[dict]:

    all_chunks = []

    for section_name, section_text in sections.items():

        chunks = chunk_text(
            section_text,
            chunk_size,
            overlap
        )

        for index, chunk in enumerate(chunks):

            all_chunks.append({
                "section": section_name,
                "chunk_index": index,
                "text": chunk
            })

    return all_chunks
