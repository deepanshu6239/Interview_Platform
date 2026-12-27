from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.core.dependencies import get_current_user
from app.schemas.submission import SubmissionCreate, SubmissionResponse
from app.services.submission import create_submission

router = APIRouter(
    prefix="/submissions",
    tags=["Submissions"]
)


@router.post("/", response_model=SubmissionResponse)
def submit_code(
    data: SubmissionCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    if current_user.role != "candidate":
        raise HTTPException(
            status_code=403,
            detail="Only candidates can submit code"
        )

    submission = create_submission(
        db=db,
        question_id=data.question_id,
        candidate_id=current_user.id,
        source_code=data.source_code,
        language=data.language
    )

    return submission