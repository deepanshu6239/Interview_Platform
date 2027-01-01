
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import EmailStr

from app.database.connection import get_db
from app.core.dependencies import get_current_user
from app.models.user import User
from app.schemas.user import UserResponse

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


@router.get("/candidates", response_model=UserResponse)
def find_candidate_by_email(
    email: EmailStr,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role != "interviewer":
        raise HTTPException(
            status_code=403,
            detail="Only interviewers can search candidates"
        )

    candidate = db.query(User).filter(
        User.email == str(email),
        User.role == "candidate",
        User.is_active == True
    ).first()

    if not candidate:
        raise HTTPException(
            status_code=404,
            detail="Active candidate not found"
        )

    return candidate
