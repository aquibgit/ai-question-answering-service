from app.retrieval import retrieve_documents

results = retrieve_documents(
    "What is FastAPI?"
)

print(results)