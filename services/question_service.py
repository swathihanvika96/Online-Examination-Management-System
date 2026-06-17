from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import or_

from models.question import Question
from models.exam import Exam


class QuestionService:

    @staticmethod
    def create_question(question, db: Session):

        exam = (
            db.query(Exam)
            .filter(Exam.id == question.exam_id)
            .first()
        )

        if not exam:
            raise HTTPException(
                status_code=404,
                detail="Exam not found."
            )

        if question.correct_answer.upper() not in [
            "A", "B", "C", "D"
        ]:
            raise HTTPException(
                status_code=400,
                detail="Correct answer must be A, B, C or D."
            )

        new_question = Question(
            exam_id=question.exam_id,
            question_text=question.question_text,
            option_a=question.option_a,
            option_b=question.option_b,
            option_c=question.option_c,
            option_d=question.option_d,
            correct_answer=question.correct_answer.upper()
        )

        db.add(new_question)
        db.commit()
        db.refresh(new_question)

        return {
            "message": "Question added successfully.",
            "question": new_question
        }

    @staticmethod
    def get_all_questions(db: Session):

        return (
            db.query(Question)
            .all()
        )

    @staticmethod
    def get_question_by_id(question_id: int, db: Session):

        question = (
            db.query(Question)
            .filter(Question.id == question_id)
            .first()
        )

        if not question:
            raise HTTPException(
                status_code=404,
                detail="Question not found."
            )

        return question

    @staticmethod
    def get_questions_by_exam(
        exam_id: int,
        db: Session
    ):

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

        return (
            db.query(Question)
            .filter(
                Question.exam_id == exam_id
            )
            .all()
        )

    @staticmethod
    def search_questions(
        keyword: str,
        db: Session
    ):

        return (
            db.query(Question)
            .filter(
                or_(
                    Question.question_text.ilike(
                        f"%{keyword}%"
                    ),
                    Question.option_a.ilike(
                        f"%{keyword}%"
                    ),
                    Question.option_b.ilike(
                        f"%{keyword}%"
                    ),
                    Question.option_c.ilike(
                        f"%{keyword}%"
                    ),
                    Question.option_d.ilike(
                        f"%{keyword}%"
                    )
                )
            )
            .all()
        )

    @staticmethod
    def get_questions_with_pagination(
        page: int,
        limit: int,
        db: Session
    ):

        offset = (page - 1) * limit

        return (
            db.query(Question)
            .offset(offset)
            .limit(limit)
            .all()
        )
    
    @staticmethod
    def update_question(
        question_id: int,
        question_data,
        db: Session
    ):

        question = (
            db.query(Question)
            .filter(Question.id == question_id)
            .first()
        )

        if not question:
            raise HTTPException(
                status_code=404,
                detail="Question not found."
            )

        exam = (
            db.query(Exam)
            .filter(Exam.id == question_data.exam_id)
            .first()
        )

        if not exam:
            raise HTTPException(
                status_code=404,
                detail="Exam not found."
            )

        answer = question_data.correct_answer.upper()

        if answer not in ["A", "B", "C", "D"]:
            raise HTTPException(
                status_code=400,
                detail="Correct answer must be A, B, C or D."
            )

        question.exam_id = question_data.exam_id
        question.question_text = question_data.question_text
        question.option_a = question_data.option_a
        question.option_b = question_data.option_b
        question.option_c = question_data.option_c
        question.option_d = question_data.option_d
        question.correct_answer = answer

        db.commit()
        db.refresh(question)

        return {
            "message": "Question updated successfully.",
            "question": question
        }

    @staticmethod
    def delete_question(
        question_id: int,
        db: Session
    ):

        question = (
            db.query(Question)
            .filter(Question.id == question_id)
            .first()
        )

        if not question:
            raise HTTPException(
                status_code=404,
                detail="Question not found."
            )

        db.delete(question)
        db.commit()

        return {
            "message": "Question deleted successfully."
        }

    @staticmethod
    def validate_minimum_questions(
        exam_id: int,
        db: Session
    ):

        count = (
            db.query(Question)
            .filter(
                Question.exam_id == exam_id
            )
            .count()
        )

        if count < 5:
            raise HTTPException(
                status_code=400,
                detail="Exam must contain at least 5 questions."
            )

        return True

    @staticmethod
    def total_questions(db: Session):

        return (
            db.query(Question)
            .count()
        )

    @staticmethod
    def question_exists(
        question_id: int,
        db: Session
    ):

        return (
            db.query(Question)
            .filter(
                Question.id == question_id
            )
            .first()
        )