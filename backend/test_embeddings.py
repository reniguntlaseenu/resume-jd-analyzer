from app.services.embedding_service import generate_embedding


text = "Python, Machine Learning and RAG experience"

embedding = generate_embedding(text)

print("Embedding generated successfully!")
print("Vector dimensions:", len(embedding))
print("First 10 values:", embedding[:10])
