from pydantic import BaseModel

class DocumentRequest(BaseModel):
    text: str

class QuestionRequest(BaseModel):
    question: str