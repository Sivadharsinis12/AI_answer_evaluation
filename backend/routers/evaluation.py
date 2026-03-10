from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from models import Evaluation
from schemas import EvaluationRequest, EvaluationResponse
from services.similarity import calculate_similarity
from services.scoring import calculate_marks

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/evaluate", response_model=EvaluationResponse)
def evaluate(data: EvaluationRequest, db: Session = Depends(get_db)):

    similarity = calculate_similarity(
        data.model_answer,
        data.student_answer
    )

    marks = calculate_marks(similarity, data.max_marks)
    
    # Calculate confidence score as percentage (marks/max_marks * 100)
    confidence_score = round((marks / data.max_marks) * 100, 2)

    new_eval = Evaluation(
        subject=data.subject,
        question=data.question,
        model_answer=data.model_answer,
        student_answer=data.student_answer,
        similarity_score=similarity,
        marks=marks,
        max_marks=data.max_marks
    )

    db.add(new_eval)
    db.commit()

    return {
        "similarity_score": similarity,
        "marks": marks,
        "max_marks": data.max_marks,
        "confidence_score": confidence_score,
        "model_answer": data.model_answer,
        "student_answer": data.student_answer,
        "subject": data.subject,
        "question": data.question
    }
