from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import relationship

from database import Base


class Exam(Base):
    __tablename__ = "exams"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String(200), nullable=False)

    category = Column(String(100), index=True)

    duration = Column(Integer)

    is_active = Column(Boolean, default=True)

    questions = relationship(
        "Question",
        back_populates="exam",
        cascade="all, delete"
    )

    attempts = relationship(
        "Attempt",
        back_populates="exam",
        cascade="all, delete"
    )