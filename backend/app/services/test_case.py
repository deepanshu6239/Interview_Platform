from sqlalchemy.orm import Session

from app.models.test_case import TestCase
from app.schemas.test_case import TestCaseCreate


def create_test_case(db: Session, test_case_data: TestCaseCreate):
    new_test_case = TestCase(
        question_id=test_case_data.question_id,
        input_data=test_case_data.input_data,
        expected_output=test_case_data.expected_output,
        is_hidden=test_case_data.is_hidden
    )

    db.add(new_test_case)
    db.commit()
    db.refresh(new_test_case)

    return new_test_case


def get_test_cases(db: Session, question_id: int):
    return db.query(TestCase).filter(
        TestCase.question_id == question_id
    ).all()