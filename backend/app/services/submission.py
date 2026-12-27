from sqlalchemy.orm import Session

from app.models.submission import Submission
from app.models.test_case import TestCase
from app.services.code_executor import execute_code


def evaluate_test_cases(
    db: Session,
    question_id: int,
    source_code: str
):
    test_cases = db.query(TestCase).filter(
        TestCase.question_id == question_id,
        TestCase.is_hidden == False
    ).all()

    if not test_cases:
        return {
            "all_passed": False,
            "passed": 0,
            "total": 0,
            "message": "No test cases found"
        }

    passed = 0

    for test_case in test_cases:
        result = execute_code(
        source_code=source_code,
        input_data=test_case.input_data
)

        if not result["success"]:
            return {
                "all_passed": False,
                "passed": passed,
                "total": len(test_cases),
                "message": result["stderr"]
            }

        actual_output = result["stdout"].strip()
        expected_output = test_case.expected_output.strip()

        if actual_output == expected_output:
            passed += 1

    return {
        "all_passed": passed == len(test_cases),
        "passed": passed,
        "total": len(test_cases),
        "message": "Some test cases failed"
    }


def create_submission(
    db: Session,
    question_id: int,
    candidate_id: int,
    source_code: str,
    language: str
):
    submission = Submission(
        question_id=question_id,
        candidate_id=candidate_id,
        source_code=source_code,
        language=language,
        status="running"
    )

    db.add(submission)
    db.commit()
    db.refresh(submission)

    if language.lower() != "python":
        submission.status = "failed"
        submission.stderr = "Currently only Python is supported."

    else:
        evaluation = evaluate_test_cases(
            db=db,
            question_id=question_id,
            source_code=source_code
        )

        submission.status = (
            "accepted" if evaluation["all_passed"] else "failed"
        )

        submission.stdout = (
            f"Passed {evaluation['passed']}/{evaluation['total']} test cases"
        )

        submission.stderr = (
            None if evaluation["all_passed"]
            else evaluation["message"]
        )

    db.commit()
    db.refresh(submission)

    return submission