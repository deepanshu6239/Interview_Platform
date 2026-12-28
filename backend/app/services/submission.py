from sqlalchemy.orm import Session

from app.models.submission import Submission
from app.models.test_case import TestCase
from app.services.code_executor import execute_code


def evaluate_test_cases(
    db: Session,
    question_id: int,
    source_code: str
):
    # Fetch ALL test cases, including hidden ones
    test_cases = (
        db.query(TestCase)
        .filter(TestCase.question_id == question_id)
        .order_by(TestCase.id)
        .all()
    )

    if not test_cases:
        return {
            "status": "failed",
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

        if result["timed_out"]:
            return {
                "status": "time_limit_exceeded",
                "passed": passed,
                "total": len(test_cases),
                "message": "Code execution timed out"
            }

        if not result["success"]:
            return {
                "status": "runtime_error",
                "passed": passed,
                "total": len(test_cases),
                "message": result["stderr"]
            }

        actual_output = result["stdout"].strip()
        expected_output = test_case.expected_output.strip()

        if actual_output == expected_output:
            passed += 1
        else:
            return {
                "status": "wrong_answer",
                "passed": passed,
                "total": len(test_cases),
                "message": "Output did not match expected output"
            }

    return {
        "status": "accepted",
        "passed": passed,
        "total": len(test_cases),
        "message": None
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

        submission.status = evaluation["status"]

        submission.stdout = (
            f"Passed {evaluation['passed']}/{evaluation['total']} test cases"
        )

        submission.stderr = evaluation["message"]

    db.commit()
    db.refresh(submission)

    return submission