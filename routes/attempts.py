from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from database import get_db

from schemas.attempt import (
    StartAttempt,
    SubmitAttempt
)

from services.attempt_service import AttemptService

from utils.dependencies import (
    student_required,
    admin_required
)

router = APIRouter()


# -------------------------------
# Start Exam
# -------------------------------
@router.post("/start")
def start_exam(
    attempt: StartAttempt,
    db: Session = Depends(get_db),
    user=Depends(student_required)
):
    return AttemptService.start_exam(
        attempt,
        db
    )


# -------------------------------
# Submit Exam
# -------------------------------
@router.post("/submit")
def submit_exam(
    attempt: SubmitAttempt,
    db: Session = Depends(get_db),
    user=Depends(student_required)
):
    return AttemptService.submit_exam(
        attempt,
        db
    )


# -------------------------------
# Get Attempts by Status
# -------------------------------
@router.get("/status")
def get_attempts_status(
    status: str,
    db: Session = Depends(get_db),
    user=Depends(admin_required)
):
    return AttemptService.get_attempts_by_status(
        status,
        db
    )


# -------------------------------
# Get Student Attempts
# -------------------------------
@router.get("/student/{student_id}")
def student_attempts(
    student_id: int,
    db: Session = Depends(get_db),
    user=Depends(admin_required)
):
    return AttemptService.get_student_attempts(
        student_id,
        db
    )


# -------------------------------
# Get All Attempts
# -------------------------------
@router.get("/")
def get_all_attempts(
    page: int = 1,
    limit: int = 10,
    db: Session = Depends(get_db),
    user=Depends(admin_required)
):
    return AttemptService.get_all_attempts(
        db,
        page,
        limit
    )


# -------------------------------
# Get Attempt By ID
# -------------------------------
@router.get("/{attempt_id}")
def get_attempt(
    attempt_id: int,
    db: Session = Depends(get_db),
    user=Depends(admin_required)
):
    return AttemptService.get_attempt(
        attempt_id,
        db
    )


# -------------------------------
# Delete Attempt
# -------------------------------
@router.delete("/{attempt_id}")
def delete_attempt(
    attempt_id: int,
    db: Session = Depends(get_db),
    user=Depends(admin_required)
):
    return AttemptService.delete_attempt(
        attempt_id,
        db
    )