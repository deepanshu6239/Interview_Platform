from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime


class InterviewCreate(BaseModel):
    title: str = Field(min_length=3, max_length=150)
    description: str | None = None
    candidate_id: int | None = None
    scheduled_at: datetime
    duration_minutes: int = Field(default=60, gt=0)


class InterviewResponse(BaseModel):
    id: int
    title: str
    description: str | None
    interviewer_id: int
    candidate_id: int | None
    scheduled_at: datetime
    duration_minutes: int
    status: str

    model_config = ConfigDict(from_attributes=True)