from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import ForeignKey

from sqlalchemy.orm import relationship

from database import Base


class Question(Base):

    __tablename__ = "questions"

    id = Column(Integer, primary_key=True, index=True)

    exam_id = Column(
        Integer,
        ForeignKey("exams.id")
    )

    question_text = Column(String(500))

    option_a = Column(String(200))

    option_b = Column(String(100))

    option_c = Column(String(100))

    option_d = Column(String(100))

    correct_answer = Column(String(100))

    exam = relationship(
        "Exam",
        back_populates="questions"
    )