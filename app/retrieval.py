from app.database import SessionLocal
from app.models import Document
from app.embeddings import generate_embedding

import numpy as np


def cosine_similarity(v1, v2):
    v1 = np.array(v1)
    v2 = np.array(v2)

    return np.dot(v1, v2) / (
        np.linalg.norm(v1) * np.linalg.norm(v2)
    )


def retrieve_documents(question, top_k=3, threshold=0.4):

    db = SessionLocal()

    try:

        query_embedding = generate_embedding(question)

        documents = db.query(Document).all()

        scores = []

        for doc in documents:

            similarity = cosine_similarity(
                query_embedding,
                doc.embedding
            )

            if similarity > threshold:
                scores.append(
                    (similarity, doc.content)
                )

        scores.sort(
            reverse=True,
            key=lambda x: x[0]
        )

        results = []

        for item in scores:
            if item[1] not in results:
                results.append(item[1])

        return results[:top_k]

    finally:
        db.close()