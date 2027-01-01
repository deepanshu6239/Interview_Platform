
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.core.dependencies import get_current_user
from app.models.user import User
from app.schemas.interview import InterviewCreate, InterviewResponse
from app.services.interview import (
    create_interview,
    get_interviews,
    get_interview_by_id
)

router = APIRouter(
    prefix="/interviews",
    tags=["Interviews"]
)


@router.post(
    "/",
    response_model=InterviewResponse,
    status_code=status.HTTP_201_CREATED
)
def create_new_interview(
    interview_data: InterviewCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role != "interviewer":
        raise HTTPException(
            status_code=403,
            detail="Only interviewers can create interviews"
        )

    return create_interview(
        db,
        interview_data,
        current_user.id
    )


@router.get("/", response_model=list[InterviewResponse])
def list_interviews(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_interviews(db, current_user.id)


@router.get("/{interview_id}", response_model=InterviewResponse)
def get_single_interview(
    interview_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    interview = get_interview_by_id(db, interview_id)

    if interview is None or current_user.id not in (
        interview.interviewer_id,
        interview.candidate_id
    ):
        raise HTTPException(
            status_code=404,
            detail="Interview not found"
        )

    return interview
