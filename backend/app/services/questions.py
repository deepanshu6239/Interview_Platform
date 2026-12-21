from sqlalchemy.orm import Session

from app.models.questions import Question
from app.models.interview import Interview
from app.schemas.questions import QuestionCreate


def create_question(db: Session, question_data: QuestionCreate):
    interview = db.query(Interview).filter(
        Interview.id == question_data.interview_id
    ).first()

    if not interview:
        return None

    new_question = Question(
        interview_id=question_data.interview_id,
        title=question_data.title,
        description=question_data.description,
        difficulty=question_data.difficulty,
        constraints=question_data.constraints
    )

    db.add(new_question)
    db.commit()
    db.refresh(new_question)

    return new_question


def get_questions(db: Session, interview_id: int):
    return db.query(Question).filter(
        Question.interview_id == interview_id
    ).all()