
import os


MODEL_NAME = "gemma3:latest"
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "python").strip().lower()


def generate_answer(prompt: str) -> str:
    """
    Generate an answer using the configured provider.

    Python mode is the default and does not import Ollama.
    Ollama can be enabled later using LLM_PROVIDER=ollama.
    """
    if not prompt or not prompt.strip():
        return ""

    if LLM_PROVIDER == "ollama":
        import ollama

        response = ollama.chat(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": prompt}],
            options={"temperature": 0.2},
        )
        return response["message"]["content"].strip()

    if LLM_PROVIDER == "python":
        return (
            "LLM generation is disabled in Python mode. "
            "Use the relevant rule-based service for this task."
        )

    raise ValueError(
        f"Unsupported LLM_PROVIDER: {LLM_PROVIDER!r}. "
        "Choose 'python' or 'ollama'."
    )

