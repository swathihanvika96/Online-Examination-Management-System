from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from models.attempt import Attempt
from models.student import Student
from models.exam import Exam
from models.question import Question


class AttemptService:

    @staticmethod
    def start_exam(data, db: Session):

        student = (
            db.query(Student)
            .filter(Student.id == data.student_id)
            .first()
        )

        if not student:
            raise HTTPException(
                status_code=404,
                detail="Student not found."
            )

        exam = (
            db.query(Exam)
            .filter(Exam.id == data.exam_id)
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

        duplicate = (
            db.query(Attempt)
            .filter(
                Attempt.student_id == data.student_id,
                Attempt.exam_id == data.exam_id
            )
            .first()
        )

        if duplicate:
            raise HTTPException(
                status_code=400,
                detail="Student has already attempted this exam."
            )

        attempt = Attempt(
            student_id=data.student_id,
            exam_id=data.exam_id,
            score=0,
            status="Started"
        )

        db.add(attempt)
        db.commit()
        db.refresh(attempt)

        return {
            "message": "Exam started successfully.",
            "attempt": attempt
        }

    @staticmethod
    def submit_exam(data, db: Session):

        attempt = (
            db.query(Attempt)
            .filter(Attempt.id == data.attempt_id)
            .first()
        )

        if not attempt:
            raise HTTPException(
                status_code=404,
                detail="Attempt not found."
            )

        if attempt.status == "Completed":
            raise HTTPException(
                status_code=400,
                detail="Exam already submitted."
            )

        questions = (
            db.query(Question)
            .filter(
                Question.exam_id == attempt.exam_id
            )
            .all()
        )

        score = 0

        for question in questions:

            answer = data.answers.get(
                str(question.id)
            )

            if answer:

                if (
                    answer.upper()
                    ==
                    question.correct_answer.upper()
                ):
                    score += 1

        attempt.score = score
        attempt.status = "Completed"

        db.commit()
        db.refresh(attempt)

        return {
            "message": "Exam submitted successfully.",
            "score": score,
            "attempt": attempt
        }

    @staticmethod
    def get_attempt(
        attempt_id: int,
        db: Session
    ):

        attempt = (
            db.query(Attempt)
            .filter(
                Attempt.id == attempt_id
            )
            .first()
        )

        if not attempt:
            raise HTTPException(
                status_code=404,
                detail="Attempt not found."
            )

        return attempt
    
    @staticmethod
    def get_all_attempts(
        db: Session,
        page: int = 1,
        limit: int = 10
    ):

        offset = (page - 1) * limit

        return (
            db.query(Attempt)
            .offset(offset)
            .limit(limit)
            .all()
        )

    @staticmethod
    def get_attempts_by_status(
        status: str,
        db: Session
    ):

        return (
            db.query(Attempt)
            .filter(
                Attempt.status.ilike(status)
            )
            .all()
        )

    @staticmethod
    def get_student_attempts(
        student_id: int,
        db: Session
    ):

        student = (
            db.query(Student)
            .filter(Student.id == student_id)
            .first()
        )

        if not student:
            raise HTTPException(
                status_code=404,
                detail="Student not found."
            )

        return (
            db.query(Attempt)
            .filter(
                Attempt.student_id == student_id
            )
            .all()
        )

    @staticmethod
    def delete_attempt(
        attempt_id: int,
        db: Session
    ):

        attempt = (
            db.query(Attempt)
            .filter(
                Attempt.id == attempt_id
            )
            .first()
        )

        if not attempt:
            raise HTTPException(
                status_code=404,
                detail="Attempt not found."
            )

        db.delete(attempt)
        db.commit()

        return {
            "message": "Attempt deleted successfully."
        }

    @staticmethod
    def total_attempts(db: Session):

        return (
            db.query(Attempt)
            .count()
        )

    @staticmethod
    def attempt_exists(
        attempt_id: int,
        db: Session
    ):

        return (
            db.query(Attempt)
            .filter(
                Attempt.id == attempt_id
            )
            .first()
        )

    @staticmethod
    def exam_already_attempted(
        student_id: int,
        exam_id: int,
        db: Session
    ):

        return (
            db.query(Attempt)
            .filter(
                Attempt.student_id == student_id,
                Attempt.exam_id == exam_id
            )
            .first()
        )

    @staticmethod
    def completed_attempts(
        db: Session
    ):

        return (
            db.query(Attempt)
            .filter(
                Attempt.status == "Completed"
            )
            .count()
        )