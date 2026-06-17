from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db

from schemas.question import QuestionCreate, QuestionUpdate

from services.question_service import QuestionService

from utils.dependencies import (
    admin_required,
    get_current_user
)

router = APIRouter()


# -------------------------------
# Create Question (Admin only)
# -------------------------------
@router.post("/")
def create_question(
    question: QuestionCreate,
    db: Session = Depends(get_db),
    user=Depends(admin_required)
):
    return QuestionService.create_question(question, db)


# -------------------------------
# Get All Questions
# -------------------------------
@router.get("/")
def get_all_questions(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return QuestionService.get_all_questions(db)


# -------------------------------
# Get Question By ID
# -------------------------------
@router.get("/{question_id}")
def get_question(
    question_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return QuestionService.get_question_by_id(question_id, db)


# -------------------------------
# Get Questions by Exam
# -------------------------------
@router.get("/exam/{exam_id}")
def get_questions_by_exam(
    exam_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return QuestionService.get_questions_by_exam(exam_id, db)


# -------------------------------
# Search Questions
# -------------------------------
@router.get("/search/")
def search_questions(
    keyword: str,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return QuestionService.search_questions(keyword, db)


# -------------------------------
# Pagination
# -------------------------------
@router.get("/pagination/")
def get_questions_paginated(
    page: int = 1,
    limit: int = 10,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return QuestionService.get_questions_with_pagination(
        page,
        limit,
        db
    )


# -------------------------------
# Update Question (Admin only)
# -------------------------------
@router.put("/{question_id}")
def update_question(
    question_id: int,
    question: QuestionUpdate,
    db: Session = Depends(get_db),
    user=Depends(admin_required)
):
    return QuestionService.update_question(
        question_id,
        question,
        db
    )


# -------------------------------
# Delete Question (Admin only)
# -------------------------------
@router.delete("/{question_id}")
def delete_question(
    question_id: int,
    db: Session = Depends(get_db),
    user=Depends(admin_required)
):
    return QuestionService.delete_question(
        question_id,
        db
    )