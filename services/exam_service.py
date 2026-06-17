from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import or_

from models.exam import Exam
from models.question import Question


class ExamService:

    @staticmethod
    def create_exam(exam, db: Session):

        if exam.duration <= 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Exam duration must be greater than 0."
            )

        existing_exam = (
            db.query(Exam)
            .filter(Exam.title == exam.title)
            .first()
        )

        if existing_exam:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Exam already exists."
            )

        new_exam = Exam(
            title=exam.title,
            category=exam.category,
            duration=exam.duration,
            is_active=exam.is_active
        )

        db.add(new_exam)
        db.commit()
        db.refresh(new_exam)

        return {
            "message": "Exam created successfully.",
            "exam": new_exam
        }

    @staticmethod
    def get_all_exams(
        db: Session,
        page: int = 1,
        limit: int = 10
    ):

        offset = (page - 1) * limit

        exams = (
            db.query(Exam)
            .offset(offset)
            .limit(limit)
            .all()
        )

        return exams

    @staticmethod
    def get_exam_by_id(exam_id: int, db: Session):

        exam = (
            db.query(Exam)
            .filter(Exam.id == exam_id)
            .first()
        )

        if not exam:
            raise HTTPException(
                status_code=404,
                detail="Exam not found."
            )

        return exam

    @staticmethod
    def search_exams(keyword: str, db: Session):

        exams = (
            db.query(Exam)
            .filter(
                or_(
                    Exam.title.ilike(f"%{keyword}%"),
                    Exam.category.ilike(f"%{keyword}%")
                )
            )
            .all()
        )

        return exams

    @staticmethod
    def filter_by_category(category: str, db: Session):

        exams = (
            db.query(Exam)
            .filter(Exam.category.ilike(category))
            .all()
        )

        return exams

    @staticmethod
    def get_exam_questions(exam_id: int, db: Session):

        exam = (
            db.query(Exam)
            .filter(Exam.id == exam_id)
            .first()
        )

        if not exam:
            raise HTTPException(
                status_code=404,
                detail="Exam not found."
            )

        questions = (
            db.query(Question)
            .filter(Question.exam_id == exam_id)
            .all()
        )

        return questions

    @staticmethod
    def validate_exam_active(exam_id: int, db: Session):

        exam = (
            db.query(Exam)
            .filter(Exam.id == exam_id)
            .first()
        )

        if not exam:
            raise HTTPException(
                status_code=404,
                detail="Exam not found."
            )

        if not exam.is_active:
            raise HTTPException(
                status_code=400,
                detail="Inactive exam cannot be attempted."
            )

        return exam
    
    @staticmethod
    def update_exam(exam_id: int, exam_data, db: Session):

        exam = (
            db.query(Exam)
            .filter(Exam.id == exam_id)
            .first()
        )

        if not exam:
            raise HTTPException(
                status_code=404,
                detail="Exam not found."
            )

        if exam_data.duration <= 0:
            raise HTTPException(
                status_code=400,
                detail="Duration must be greater than 0."
            )

        duplicate = (
            db.query(Exam)
            .filter(
                Exam.title == exam_data.title,
                Exam.id != exam_id
            )
            .first()
        )

        if duplicate:
            raise HTTPException(
                status_code=400,
                detail="Exam title already exists."
            )

        exam.title = exam_data.title
        exam.category = exam_data.category
        exam.duration = exam_data.duration
        exam.is_active = exam_data.is_active

        db.commit()
        db.refresh(exam)

        return {
            "message": "Exam updated successfully.",
            "exam": exam
        }

    @staticmethod
    def delete_exam(exam_id: int, db: Session):

        exam = (
            db.query(Exam)
            .filter(Exam.id == exam_id)
            .first()
        )

        if not exam:
            raise HTTPException(
                status_code=404,
                detail="Exam not found."
            )

        db.delete(exam)
        db.commit()

        return {
            "message": "Exam deleted successfully."
        }

    @staticmethod
    def activate_exam(exam_id: int, db: Session):

        exam = (
            db.query(Exam)
            .filter(Exam.id == exam_id)
            .first()
        )

        if not exam:
            raise HTTPException(
                status_code=404,
                detail="Exam not found."
            )

        exam.is_active = True

        db.commit()

        return {
            "message": "Exam activated successfully."
        }

    @staticmethod
    def deactivate_exam(exam_id: int, db: Session):

        exam = (
            db.query(Exam)
            .filter(Exam.id == exam_id)
            .first()
        )

        if not exam:
            raise HTTPException(
                status_code=404,
                detail="Exam not found."
            )

        exam.is_active = False

        db.commit()

        return {
            "message": "Exam deactivated successfully."
        }

    @staticmethod
    def total_exams(db: Session):

        return db.query(Exam).count()

    @staticmethod
    def exam_exists(exam_id: int, db: Session):

        return (
            db.query(Exam)
            .filter(Exam.id == exam_id)
            .first()
        )

    @staticmethod
    def validate_minimum_questions(exam_id: int, db: Session):

        count = (
            db.query(Question)
            .filter(Question.exam_id == exam_id)
            .count()
        )

        if count < 5:
            raise HTTPException(
                status_code=400,
                detail="Each exam must contain at least 5 questions."
            )

        return True