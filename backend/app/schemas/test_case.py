from pydantic import BaseModel, ConfigDict


class TestCaseCreate(BaseModel):
    question_id: int
    input_data: str
    expected_output: str
    is_hidden: bool = False


class TestCaseResponse(BaseModel):
    id: int
    question_id: int
    input_data: str
    expected_output: str
    is_hidden: bool

    model_config = ConfigDict(from_attributes=True)