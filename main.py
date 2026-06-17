from fastapi import FastAPI

from database import Base
from database import engine

from routes.auth import router as auth_router
from routes.students import router as student_router
from routes.exams import router as exam_router
from routes.questions import router as question_router
from routes.attempts import router as attempt_router
from routes.results import router as result_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Online Examination System"
)

app.include_router(
    auth_router,
    prefix="/api/v1/auth",
    tags=["Authentication"]
)

app.include_router(
    student_router,
    prefix="/api/v1/students",
    tags=["Students"]
)

app.include_router(
    exam_router,
    prefix="/api/v1/exams",
    tags=["Exams"]
)

app.include_router(
    question_router,
    prefix="/api/v1/questions",
    tags=["Questions"]
)

app.include_router(
    attempt_router,
    prefix="/api/v1/attempts",
    tags=["Attempts"]
)

app.include_router(
    result_router,
    prefix="/api/v1/results",
    tags=["Results"]
)


@app.get("/")
def home():
    return {
        "message": "Online Examination Management System API"
    }