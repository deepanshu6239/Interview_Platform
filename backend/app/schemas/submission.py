from datetime import datetime
from pydantic import BaseModel, Field


class SubmissionCreate(BaseModel):
    question_id: int
    source_code: str = Field(min_length=1)
    language: str = "python"


class SubmissionResponse(BaseModel):
    id: int
    question_id: int
    candidate_id: int
    language: str
    status: str
    stdout: str | None
    stderr: str | None
    created_at: datetime

    model_config = {"from_attributes": True}