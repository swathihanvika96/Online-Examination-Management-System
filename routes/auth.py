from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db

from schemas.student import StudentCreate
from schemas.auth import Login

from services.auth_service import AuthService

router = APIRouter()


@router.post("/register")
def register(
    student: StudentCreate,
    db: Session = Depends(get_db)
):
    return AuthService.register(student, db)


@router.post("/login")
def login(
    login_data: Login,
    db: Session = Depends(get_db)
):
    return AuthService.login(login_data, db)