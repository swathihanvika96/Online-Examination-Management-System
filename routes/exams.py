from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db

from schemas.exam import ExamCreate

from services.exam_service import ExamService

from utils.dependencies import (
    admin_required,
    get_current_user
)

router = APIRouter()


# Create Exam
@router.post("/")
def create_exam(
    exam: ExamCreate,
    db: Session = Depends(get_db),
    user=Depends(admin_required)
):
    return ExamService.create_exam(exam, db)


# Get All Exams
@router.get("/")
def get_all_exams(
    page: int = 1,
    limit: int = 10,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return ExamService.get_all_exams(
        db,
        page,
        limit
    )


# Get Exam By ID
@router.get("/{exam_id}")
def get_exam(
    exam_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return ExamService.get_exam_by_id(
        exam_id,
        db
    )


# Update Exam
@router.put("/{exam_id}")
def update_exam(
    exam_id: int,
    exam: ExamCreate,
    db: Session = Depends(get_db),
    user=Depends(admin_required)
):
    return ExamService.update_exam(
        exam_id,
        exam,
        db
    )


# Delete Exam
@router.delete("/{exam_id}")
def delete_exam(
    exam_id: int,
    db: Session = Depends(get_db),
    user=Depends(admin_required)
):
    return ExamService.delete_exam(
        exam_id,
        db
    )


# Search Exams
@router.get("/search/")
def search_exam(
    keyword: str,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return ExamService.search_exams(
        keyword,
        db
    )


# Filter by Category
@router.get("/category/")
def filter_category(
    category: str,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return ExamService.filter_by_category(
        category,
        db
    )


# Get Questions of an Exam
@router.get("/{exam_id}/questions")
def exam_questions(
    exam_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return ExamService.get_exam_questions(
        exam_id,
        db
    )


# Activate Exam
@router.put("/{exam_id}/activate")
def activate_exam(
    exam_id: int,
    db: Session = Depends(get_db),
    user=Depends(admin_required)
):
    return ExamService.activate_exam(
        exam_id,
        db
    )


# Deactivate Exam
@router.put("/{exam_id}/deactivate")
def deactivate_exam(
    exam_id: int,
    db: Session = Depends(get_db),
    user=Depends(admin_required)
):
    return ExamService.deactivate_exam(
        exam_id,
        db
    )