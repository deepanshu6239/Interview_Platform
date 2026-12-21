from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.core.dependencies import get_current_user
from app.models.user import User
from app.schemas.questions import QuestionCreate, QuestionResponse
from app.services.questions import create_question, get_questions
from app.models.interview import Interview

router = APIRouter(
    prefix="/questions",
    tags=["Questions"]
)


@router.post("/", response_model=QuestionResponse, status_code=201)
def add_question(
    question_data: QuestionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    interview = db.query(Interview).filter(
        Interview.id == question_data.interview_id,
        Interview.interviewer_id == current_user.id
    ).first()

    if not interview:
        raise HTTPException(
            status_code=404,
            detail="Interview not found or access denied"
        )

    return create_question(db, question_data)


@router.get("/{interview_id}", response_model=list[QuestionResponse])
def list_questions(
    interview_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    interview = db.query(Interview).filter(
        Interview.id == interview_id,
        (Interview.interviewer_id == current_user.id) |
        (Interview.candidate_id == current_user.id)
    ).first()

    if not interview:
        raise HTTPException(
            status_code=404,
            detail="Interview not found"
        )

    return get_questions(db, interview_id)