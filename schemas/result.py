from pydantic import BaseModel


class ResultResponse(BaseModel):
    student_name: str
    exam_name: str
    score: int