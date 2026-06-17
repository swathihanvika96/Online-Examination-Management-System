from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from database import Base


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(100), nullable=False)

    email = Column(String(50), unique=True, index=True, nullable=False)

    password = Column(String(100), nullable=False)

    role = Column(String(50), default="student")

    attempts = relationship(
        "Attempt",
        back_populates="student",
        cascade="all, delete"
    )