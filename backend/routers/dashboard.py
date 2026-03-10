from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from models import Evaluation

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/dashboard")
def dashboard(db: Session = Depends(get_db)):

    evaluations = db.query(Evaluation).all()

    total = len(evaluations)

    if total == 0:
        avg_score = 0
    else:
        avg_score = sum(e.marks for e in evaluations) / total

    return {
        "total_evaluations": total,
        "average_score": avg_score
    }