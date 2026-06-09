from fastapi import APIRouter, HTTPException

from app.schemas import DocumentRequest, QuestionRequest
from app.embeddings import generate_embedding
from app.database import SessionLocal
from app.models import Document
from app.retrieval import retrieve_documents
from app.llm import ask_llm
from app.logger import logger

router = APIRouter()


@router.post("/documents")
def add_document(doc: DocumentRequest):

    db = SessionLocal()

    try:
        logger.info(f"Adding document: {doc.text[:50]}")

        embedding = generate_embedding(doc.text)

        document = Document(
            content=doc.text,
            embedding=embedding
        )

        db.add(document)
        db.commit()

        logger.info("Document stored successfully")

        return {
            "message": "Document stored successfully"
        }

    except Exception as e:

        logger.error(
            f"Error storing document: {str(e)}"
        )

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

    finally:
        db.close()


@router.post("/ask")
def ask_question(data: QuestionRequest):

    try:
        logger.info(
            f"Question received: {data.question}"
        )

        documents = retrieve_documents(
            data.question
        )

        logger.info(
            f"Retrieved {len(documents)} documents"
        )

        context = "\n".join(documents)

        answer = ask_llm(
            data.question,
            context
        )

        logger.info(
            "Answer generated successfully"
        )

        return {
            "question": data.question,
            "answer": answer,
            "sources": documents
        }

    except Exception as e:

        logger.error(
            f"Error answering question: {str(e)}"
        )

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )