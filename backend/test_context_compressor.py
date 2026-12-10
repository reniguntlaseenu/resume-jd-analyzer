from app.services.context_compressor import compress_context


query = "Does this candidate have Python experience?"


documents = [
    """
    Programming Languages: Python, SQL

    Machine Learning: Supervised Learning, Classification,
    Predictive Modeling, Feature Engineering, Model Evaluation,
    Model Deployment

    Deep Learning: Neural Networks, Convolutional Neural Networks,
    TensorFlow, Keras

    Libraries: NumPy, Pandas, Matplotlib, Scikit-learn, Streamlit
    """,

    """
    Machine Learning Intern — Pluto Academy

    Completed a structured Machine Learning internship covering
    supervised learning, model building, and evaluation techniques
    using Python.

    Applied data analysis and predictive modeling concepts to
    hands-on projects.
    """
]


print("Compressing context...", flush=True)


compressed = compress_context(
    query,
    documents
)


print("\n========== COMPRESSED CONTEXT ==========\n")

print(compressed)
