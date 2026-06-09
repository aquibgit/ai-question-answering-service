from app.llm import ask_llm
from app.schemas import QuestionRequest
from app.retrieval import retrieve_documents
from app.llm import ask_llm

@router.post("/ask")
def ask_question(data: QuestionRequest):

    try:
        documents = retrieve_documents(
            data.question
        )

        context = "\n".join(documents)

        answer = ask_llm(
            data.question,
            context
        )

        return {
            "question": data.question,
            "answer": answer,
            "sources": documents
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

answer = ask_llm(
    "What is FastAPI?",
    "FastAPI is a modern Python framework used to build APIs."
)

print(answer)