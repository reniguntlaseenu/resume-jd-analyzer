
import re


def transform_query(query: str) -> str:
    """
    Normalize a user's question into a concise search query
    without using an LLM.
    """
    if not query or not query.strip():
        return ""

    # Remove common question words that often add little to retrieval.
    stop_words = {
        "a", "an", "the", "is", "are", "am", "was", "were",
        "do", "does", "did", "have", "has", "had",
        "i", "we", "you", "he", "she", "they", "it",
        "my", "our", "your", "me", "please",
        "can", "could", "would", "should",
        "what", "which", "who", "when", "where", "why", "how",
        "tell", "show", "explain", "find", "give",
        "about", "for", "to", "of", "in", "on", "with",
        "and", "or", "but", "from", "by",
        "experience", "mention", "mentioned"
    }

    # Preserve technical terms such as C++, C#, .NET, and Node.js.
    tokens = re.findall(
        r"\.NET|C\+\+|C#|[A-Za-z0-9]+(?:[.#/+_-][A-Za-z0-9+#]+)*",
        query
    )

    keywords = [
        token for token in tokens
        if token.lower() not in stop_words
    ]

    if not keywords:
        return query.strip()

    # Remove duplicate terms without changing their order.
    unique_keywords = list(dict.fromkeys(keywords))

    return " ".join(unique_keywords)
