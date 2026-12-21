from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.core.dependencies import get_current_user
from app.models.user import User
from app.models.questions import Question
from app.models.interview import Interview
from app.schemas.test_case import TestCaseCreate, TestCaseResponse
from app.services.test_case import create_test_case, get_test_cases

router = APIRouter(prefix="/test-cases", tags=["Test Cases"])


@router.post("/", response_model=TestCaseResponse, status_code=201)
def add_test_case(
    test_case_data: TestCaseCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    question = db.query(Question).join(
        Interview, Question.interview_id == Interview.id
    ).filter(
        Question.id == test_case_data.question_id,
        Interview.interviewer_id == current_user.id
    ).first()

    if not question:
        raise HTTPException(status_code=404, detail="Question not found or access denied")

    return create_test_case(db, test_case_data)


@router.get("/{question_id}", response_model=list[TestCaseResponse])
def list_test_cases(
    question_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    question = db.query(Question).join(
        Interview, Question.interview_id == Interview.id
    ).filter(
        Question.id == question_id,
        (Interview.interviewer_id == current_user.id) |
        (Interview.candidate_id == current_user.id)
    ).first()

    if not question:
        raise HTTPException(status_code=404, detail="Question not found")

    query = db.query(
        __import__("app.models.test_case", fromlist=["TestCase"]).TestCase
    ).filter_by(question_id=question_id)

    if current_user.role != "interviewer":
        query = query.filter_by(is_hidden=False)

    return query.all()