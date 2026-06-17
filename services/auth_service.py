from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from models.student import Student
from schemas.student import StudentCreate
from schemas.auth import Login
from security import (
    hash_password,
    verify_password,
    create_access_token
)


class AuthService:

    @staticmethod
    def register(student: StudentCreate, db: Session):

        # Check existing email
        existing_student = (
            db.query(Student)
            .filter(Student.email == student.email)
            .first()
        )

        if existing_student:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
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
            "message": "Student registered successfully",
            "student": {
                "id": new_student.id,
                "name": new_student.name,
                "email": new_student.email,
                "role": new_student.role
            }
        }

    @staticmethod
    def login(login_data: Login, db: Session):

        student = (
            db.query(Student)
            .filter(Student.email == login_data.email)
            .first()
        )

        if not student:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password"
            )

        if not verify_password(
            login_data.password,
            student.password
        ):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password"
            )

        access_token = create_access_token(
            data={
                "sub": student.email,
                "student_id": student.id,
                "role": student.role
            }
        )

        return {
            "access_token": access_token,
            "token_type": "bearer",
            "student": {
                "id": student.id,
                "name": student.name,
                "email": student.email,
                "role": student.role
            }
        }

    @staticmethod
    def create_admin(db: Session):

        admin = (
            db.query(Student)
            .filter(Student.email == "admin@gmail.com")
            .first()
        )

        if admin:
            return

        admin = Student(
            name="Admin",
            email="admin@gmail.com",
            password=hash_password("admin123"),
            role="admin"
        )

        db.add(admin)
        db.commit()