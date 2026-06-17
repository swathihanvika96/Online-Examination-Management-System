from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from database import get_db

from services.result_service import ResultService

from utils.dependencies import (
    admin_required,
    get_current_user
)

router = APIRouter()


# ----------------------------------
# Get Leaderboard
# ----------------------------------
@router.get("/leaderboard")
def leaderboard(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return ResultService.leaderboard(db)


# ----------------------------------
# Get Average Score
# ----------------------------------
@router.get("/average")
def average_score(
    db: Session = Depends(get_db),
    user=Depends(admin_required)
):
    return ResultService.average_score(db)


# ----------------------------------
# Get Top Score
# ----------------------------------
@router.get("/top-score")
def top_score(
    db: Session = Depends(get_db),
    user=Depends(admin_required)
):
    return ResultService.top_score(db)


# ----------------------------------
# Get Results by Student
# ----------------------------------
@router.get("/student/{student_id}")
def student_results(
    student_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return ResultService.get_result_by_student(
        student_id,
        db
    )


# ----------------------------------
# Get All Results
# ----------------------------------
@router.get("/")
def get_results(
    page: int = 1,
    limit: int = 10,
    db: Session = Depends(get_db),
    user=Depends(admin_required)
):
    return ResultService.get_all_results(
        db,
        page,
        limit
    )