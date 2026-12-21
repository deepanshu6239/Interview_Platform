from sqlalchemy.orm import Session

from app.models.interview import Interview
from app.schemas.interview import InterviewCreate


def create_interview(
    db: Session,
    interview_data: InterviewCreate,
    interviewer_id: int
):
    new_interview = Interview(
        title=interview_data.title,
        description=interview_data.description,
        interviewer_id=interviewer_id,
        candidate_id=interview_data.candidate_id,
        scheduled_at=interview_data.scheduled_at,
        duration_minutes=interview_data.duration_minutes
    )

    db.add(new_interview)
    db.commit()
    db.refresh(new_interview)

    return new_interview


def get_interviews(db: Session, user_id: int):
    return db.query(Interview).filter(
        (Interview.interviewer_id == user_id) |
        (Interview.candidate_id == user_id)
    ).all()


def get_interview_by_id(db: Session, interview_id: int):
    return db.query(Interview).filter(
        Interview.id == interview_id
    ).first()