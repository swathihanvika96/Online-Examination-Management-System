from pydantic import BaseModel, ConfigDict


class StartAttempt(BaseModel):
    student_id: int
    exam_id: int


class SubmitAttempt(BaseModel):
    attempt_id: int
    answers: dict


class AttemptResponse(BaseModel):
    id: int
    student_id: int
    exam_id: int
    score: int
    status: str

    model_config = ConfigDict(from_attributes=True)