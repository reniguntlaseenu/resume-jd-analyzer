
import re


# Skills this extractor can recognize.
# Add more skills here as your project grows.
SKILL_ALIASES = {
    "Python": ["python"],
    "SQL": ["sql"],
    "Java": ["java"],
    "C": ["c programming", " c "],
    "C++": ["c++"],
    "JavaScript": ["javascript", "js"],
    "HTML": ["html"],
    "CSS": ["css"],
    "Machine Learning": ["machine learning", "ml"],
    "Deep Learning": ["deep learning"],
    "Artificial Intelligence": ["artificial intelligence"],
    "Natural Language Processing": ["natural language processing", "nlp"],
    "Computer Vision": ["computer vision"],
    "Data Structures": ["data structures"],
    "Algorithms": ["algorithms"],
    "DBMS": ["dbms", "database management system"],
    "Operating Systems": ["operating systems"],
    "Computer Networks": ["computer networks"],
    "Pandas": ["pandas"],
    "NumPy": ["numpy"],
    "Matplotlib": ["matplotlib"],
    "Scikit-learn": ["scikit-learn", "sklearn"],
    "TensorFlow": ["tensorflow"],
    "Keras": ["keras"],
    "PyTorch": ["pytorch"],
    "OpenCV": ["opencv"],
    "FastAPI": ["fastapi"],
    "Flask": ["flask"],
    "Django": ["django"],
    "Streamlit": ["streamlit"],
    "REST API": ["rest api", "restful api"],
    "Git": ["git"],
    "GitHub": ["github"],
    "Docker": ["docker"],
    "Linux": ["linux", "ubuntu"],
    "PostgreSQL": ["postgresql", "postgres"],
    "MySQL": ["mysql"],
    "MongoDB": ["mongodb"],
    "Redis": ["redis"],
    "ChromaDB": ["chromadb", "chroma db"],
    "FAISS": ["faiss"],
    "Vector Databases": ["vector database", "vector databases"],
    "RAG": ["retrieval augmented generation", "rag"],
    "LLMs": ["large language models", "llm", "llms"],
    "Transformers": ["transformers"],
    "Hugging Face": ["hugging face"],
    "Embeddings": ["embeddings", "embedding models"],
    "LangChain": ["langchain"],
    "LangGraph": ["langgraph"],
    "OOP": ["object oriented programming", "oop"],
    "Statistics": ["statistics", "statistical analysis"],
    "Data Analysis": ["data analysis"],
    "Data Visualization": ["data visualization"],
    "Excel": ["excel", "microsoft excel"],
    "Communication": ["communication skills"],
    "Leadership": ["leadership"],
    "Problem Solving": ["problem solving"],
}


def extract_skills(text: str) -> list:
    """Extract recognized skills explicitly mentioned in text."""
    if not isinstance(text, str) or not text.strip():
        return []

    normalized_text = text.lower()
    found = []

    for skill, aliases in SKILL_ALIASES.items():
        for alias in aliases:
            # Require word boundaries so "sql" doesn't match
            # an unrelated word containing those letters.
            pattern = r"(?<!\w)" + re.escape(alias.strip()) + r"(?!\w)"

            if re.search(pattern, normalized_text):
                found.append(skill)
                break

    return found


def extract_jd_skills(text: str) -> list:
    """Extract recognized skills from a job description."""
    return extract_skills(text)


def normalize_skill(skill: str) -> str:
    """Return a canonical name for a known skill or a readable unknown name."""
    if not isinstance(skill, str) or not skill.strip():
        return ""

    normalized = re.sub(r"\s+", " ", skill.strip()).lower()

    extra_aliases = {
        "ai/ml": "Artificial Intelligence",
        "ai ml": "Artificial Intelligence",
        "communication": "Communication",
    }

    if normalized in extra_aliases:
        return extra_aliases[normalized]

    for canonical, aliases in SKILL_ALIASES.items():
        if normalized == canonical.lower():
            return canonical

        if any(normalized == alias.strip().lower() for alias in aliases):
            return canonical

    return normalized.title()
