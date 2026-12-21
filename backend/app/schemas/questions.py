from pydantic import BaseModel, Field, ConfigDict


class QuestionCreate(BaseModel):
    interview_id: int
    title: str = Field(min_length=3, max_length=200)
    description: str
    difficulty: str = "easy"
    constraints: str | None = None


class QuestionResponse(BaseModel):
    id: int
    interview_id: int
    title: str
    description: str
    difficulty: str
    constraints: str | None

    model_config = ConfigDict(from_attributes=True)