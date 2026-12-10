from app.services.chunker import chunk_text


text = """
Python, SQL, Machine Learning, Deep Learning, TensorFlow, Keras,
NumPy, Pandas, Scikit-learn, Streamlit, RAG, ChromaDB,
FastAPI, PostgreSQL, Docker, Git, GitHub.
"""


chunks = chunk_text(
    text,
    chunk_size=100,
    overlap=20
)


for i, chunk in enumerate(chunks, start=1):
    print(f"\n--- Chunk {i} ---")
    print(chunk)
