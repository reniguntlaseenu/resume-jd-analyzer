
import re


def compress_context(query: str, documents: list[str]) -> str:
    """
    Select relevant sentences using Python rules without an LLM.
    """
    if not documents:
        return ""

    query_terms = {
        term.lower()
        for term in re.findall(r"\b[a-zA-Z0-9+#.-]+\b", query)
        if len(term) > 1
    }

    scored_sentences = []

    for doc_index, document in enumerate(documents):
        sentences = re.split(r"(?<=[.!?])\s+|\n+", document)

        for sentence_index, sentence in enumerate(sentences):
            sentence = sentence.strip()

            if not sentence:
                continue

            sentence_terms = {
                term.lower()
                for term in re.findall(
                    r"\b[a-zA-Z0-9+#.-]+\b", sentence
                )
            }

            score = len(query_terms & sentence_terms)

            if score > 0:
                scored_sentences.append(
                    (score, doc_index, sentence_index, sentence)
                )

    if not scored_sentences:
        # Avoid returning unrelated context when no terms match.
        return ""

    # Prefer sentences with more query-term matches while retaining
    # their original order for readability.
    scored_sentences.sort(key=lambda item: (-item[0], item[1], item[2]))
    selected = scored_sentences[:10]
    selected.sort(key=lambda item: (item[1], item[2]))

    return "\n".join(item[3] for item in selected)
