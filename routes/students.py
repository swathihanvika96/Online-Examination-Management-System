from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db

from schemas.student import StudentCreate

from services.student_service import StudentService

from utils.dependencies import admin_required

router = APIRouter()


@router.post("/")
def create_student(
    student: StudentCreate,
    db: Session = Depends(get_db),
    user=Depends(admin_required)
):
    return StudentService.create_student(student, db)


@router.get("/")
def get_students(
    page: int = 1,
    limit: int = 10,
    db: Session = Depends(get_db),
    user=Depends(admin_required)
):
    return StudentService.get_all_students(db, page, limit)


@router.get("/{student_id}")
def get_student(
    student_id: int,
    db: Session = Depends(get_db),
    user=Depends(admin_required)
):
    return StudentService.get_student(student_id, db)


@router.put("/{student_id}")
def update_student(
    student_id: int,
    student: StudentCreate,
    db: Session = Depends(get_db),
    user=Depends(admin_required)
):
    return StudentService.update_student(
        student_id,
        student,
        db
    )


@router.delete("/{student_id}")
def delete_student(
    student_id: int,
    db: Session = Depends(get_db),
    user=Depends(admin_required)
):
    return StudentService.delete_student(
        student_id,
        db
    )


@router.get("/search/")
def search_students(
    keyword: str,
    db: Session = Depends(get_db),
    user=Depends(admin_required)
):
    return StudentService.search_students(
        keyword,
        db
    )


@router.get("/{student_id}/exams")
def exam_history(
    student_id: int,
    db: Session = Depends(get_db),
    user=Depends(admin_required)
):
    return StudentService.get_student_exam_history(
        student_id,
        db
    )