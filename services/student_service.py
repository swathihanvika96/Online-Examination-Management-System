from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import or_

from models.student import Student
from models.attempt import Attempt
from models.exam import Exam

from schemas.student import StudentCreate
from security import hash_password


class StudentService:

    @staticmethod
    def create_student(student: StudentCreate, db: Session):

        existing = (
            db.query(Student)
            .filter(Student.email == student.email)
            .first()
        )

        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already exists"
            )

        new_student = Student(
            name=student.name,
            email=student.email,
            password=hash_password(student.password),
            role="student"
        )

        db.add(new_student)
        db.commit()
        db.refresh(new_student)

        return {
            "message": "Student created successfully",
            "student": new_student
        }

    @staticmethod
    def get_all_students(db: Session, page: int = 1, limit: int = 10):

        offset = (page - 1) * limit

        students = (
            db.query(Student)
            .offset(offset)
            .limit(limit)
            .all()
        )

        return students

    @staticmethod
    def get_student(student_id: int, db: Session):

        student = (
            db.query(Student)
            .filter(Student.id == student_id)
            .first()
        )

        if not student:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Student not found"
            )

        return student

    @staticmethod
    def update_student(student_id: int, student: StudentCreate, db: Session):

        db_student = (
            db.query(Student)
            .filter(Student.id == student_id)
            .first()
        )

        if not db_student:
            raise HTTPException(
                status_code=404,
                detail="Student not found"
            )

        existing_email = (
            db.query(Student)
            .filter(
                Student.email == student.email,
                Student.id != student_id
            )
            .first()
        )

        if existing_email:
            raise HTTPException(
                status_code=400,
                detail="Email already exists"
            )

        db_student.name = student.name
        db_student.email = student.email
        db_student.password = hash_password(student.password)

        db.commit()
        db.refresh(db_student)

        return {
            "message": "Student updated successfully",
            "student": db_student
        }

    @staticmethod
    def delete_student(student_id: int, db: Session):

        student = (
            db.query(Student)
            .filter(Student.id == student_id)
            .first()
        )

        if not student:
            raise HTTPException(
                status_code=404,
                detail="Student not found"
            )

        db.delete(student)
        db.commit()

        return {
            "message": "Student deleted successfully"
        }

    @staticmethod
    def search_students(keyword: str, db: Session):

        students = (
            db.query(Student)
            .filter(
                or_(
                    Student.name.ilike(f"%{keyword}%"),
                    Student.email.ilike(f"%{keyword}%")
                )
            )
            .all()
        )

        return students

    @staticmethod
    def get_student_exam_history(student_id: int, db: Session):

        student = (
            db.query(Student)
            .filter(Student.id == student_id)
            .first()
        )

        if not student:
            raise HTTPException(
                status_code=404,
                detail="Student not found"
            )

        attempts = (
            db.query(Attempt)
            .filter(Attempt.student_id == student_id)
            .all()
        )

        history = []

        for attempt in attempts:

            exam = (
                db.query(Exam)
                .filter(Exam.id == attempt.exam_id)
                .first()
            )

            history.append({
                "exam_id": exam.id,
                "exam_title": exam.title,
                "score": attempt.score,
                "status": attempt.status
            })

        return history

    @staticmethod
    def total_students(db: Session):

        return db.query(Student).count()

    @staticmethod
    def get_student_by_email(email: str, db: Session):

        return (
            db.query(Student)
            .filter(Student.email == email)
            .first()
        )