
import re


# Common words that carry little matching value.
STOP_WORDS = {
    "the", "and", "or", "a", "an", "to", "of", "in",
    "for", "with", "on", "is", "are", "be", "this",
    "that", "from", "as", "by", "at", "will", "should",
    "can", "may", "their", "your", "our", "into",
    "about", "above", "across", "after", "all", "also",
    "any", "applicable", "areas", "based", "both", "brief",
    "candidate", "candidates", "college", "considered",
    "course", "courses", "created", "description", "duties",
    "effective", "employment", "ensure", "etc", "experience",
    "following", "good", "high", "including", "industry",
    "job", "join", "knowledge", "maintain", "make", "must",
    "new", "one", "other", "our", "participate", "per",
    "position", "preferred", "provide", "related", "relevant",
    "required", "requirements", "responsibilities", "role",
    "skills","students", "strong", "such", "team", "their", "using",
    "various", "work", "working", "years"
}


def extract_keywords(text: str):
    """Extract meaningful words and technical terms."""

    text = text.lower()
    text = re.sub(r"[^a-z0-9+#.\-/ ]", " ", text)

    words = text.split()
    keywords = set()

    for word in words:
        word = word.strip(".,-/")

        if len(word) <= 2 or word in STOP_WORDS:
            continue

        keywords.add(word)

    return keywords


def match_keywords(resume_text: str, jd_text: str):
    """Compare meaningful resume and job-description keywords."""

    resume_keywords = extract_keywords(resume_text)
    jd_keywords = extract_keywords(jd_text)

    matched = resume_keywords & jd_keywords
    missing = jd_keywords - resume_keywords
    extra = resume_keywords - jd_keywords

    return {
        "matched": sorted(matched),
        "missing": sorted(missing),
        "extra": sorted(extra)
    }
