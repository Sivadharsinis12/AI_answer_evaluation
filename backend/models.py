from sqlalchemy import Column, Integer, String, Float
from database import Base

class Evaluation(Base):
    __tablename__ = "evaluations"

    id = Column(Integer, primary_key=True, index=True)
    subject = Column(String)
    question = Column(String)
    model_answer = Column(String)
    student_answer = Column(String)
    similarity_score = Column(Float)
    marks = Column(Integer)
    max_marks = Column(Integer)