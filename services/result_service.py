from fastapi import HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import desc

from models.attempt import Attempt
from models.student import Student
from models.exam import Exam


class ResultService:

    @staticmethod
    def get_all_results(
        db: Session,
        page: int = 1,
        limit: int = 10
    ):

        offset = (page - 1) * limit

        attempts = (
            db.query(Attempt)
            .filter(
                Attempt.status == "Completed"
            )
            .offset(offset)
            .limit(limit)
            .all()
        )

        results = []

        for attempt in attempts:

            student = (
                db.query(Student)
                .filter(
                    Student.id == attempt.student_id
                )
                .first()
            )

            exam = (
                db.query(Exam)
                .filter(
                    Exam.id == attempt.exam_id
                )
                .first()
            )

            results.append({
                "attempt_id": attempt.id,
                "student_id": student.id,
                "student_name": student.name,
                "exam_id": exam.id,
                "exam_title": exam.title,
                "score": attempt.score,
                "status": attempt.status
            })

        return results

    @staticmethod
    def get_result_by_student(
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

        attempts = (
            db.query(Attempt)
            .filter(
                Attempt.student_id == student_id,
                Attempt.status == "Completed"
            )
            .all()
        )

        results = []

        for attempt in attempts:

            exam = (
                db.query(Exam)
                .filter(
                    Exam.id == attempt.exam_id
                )
                .first()
            )

            results.append({
                "exam": exam.title,
                "score": attempt.score
            })

        return results

    @staticmethod
    def leaderboard(db: Session):

        attempts = (
            db.query(Attempt)
            .filter(
                Attempt.status == "Completed"
            )
            .order_by(
                desc(Attempt.score)
            )
            .all()
        )

        leaderboard = []

        rank = 1

        for attempt in attempts:

            student = (
                db.query(Student)
                .filter(
                    Student.id == attempt.student_id
                )
                .first()
            )

            exam = (
                db.query(Exam)
                .filter(
                    Exam.id == attempt.exam_id
                )
                .first()
            )

            leaderboard.append({
                "rank": rank,
                "student": student.name,
                "exam": exam.title,
                "score": attempt.score
            })

            rank += 1

        return leaderboard

    @staticmethod
    def top_score(db: Session):

        attempt = (
            db.query(Attempt)
            .filter(
                Attempt.status == "Completed"
            )
            .order_by(
                desc(Attempt.score)
            )
            .first()
        )

        if not attempt:
            return None

        student = (
            db.query(Student)
            .filter(
                Student.id == attempt.student_id
            )
            .first()
        )

        return {
            "student": student.name,
            "score": attempt.score
        }

    @staticmethod
    def average_score(db: Session):

        attempts = (
            db.query(Attempt)
            .filter(
                Attempt.status == "Completed"
            )
            .all()
        )

        if len(attempts) == 0:
            return {
                "average_score": 0
            }

        total = sum(
            attempt.score
            for attempt in attempts
        )

        average = total / len(attempts)

        return {
            "average_score": round(average, 2)
        }

    @staticmethod
    def total_results(db: Session):

        return (
            db.query(Attempt)
            .filter(
                Attempt.status == "Completed"
            )
            .count()
        )