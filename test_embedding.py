from app.embeddings import generate_embedding

result = generate_embedding(
    "FastAPI is a Python web framework"
)

print(len(result))
print(result[:5])