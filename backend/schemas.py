from pydantic import BaseModel

class EvaluationRequest(BaseModel):
    subject: str
    question: str
    model_answer: str
    student_answer: str
    max_marks: int


class EvaluationResponse(BaseModel):
    similarity_score: float
    marks: int
    max_marks: int
    confidence_score: float
    model_answer: str
    student_answer: str
    subject: str
    question: str
