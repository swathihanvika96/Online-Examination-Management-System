from pydantic import BaseModel,ConfigDict, field_validator
from typing import Optional

class QuestionCreate(BaseModel):
    exam_id: int
    question_text: str
    option_a: str
    option_b: str
    option_c: str
    option_d: str
    correct_answer: str

class QuestionUpdate(BaseModel):
    question_text: Optional[str] = None
    option_a: Optional[str] = None
    option_b: Optional[str] = None
    option_c: Optional[str] = None
    option_d: Optional[str] = None
    correct_answer: Optional[str] = None

    @field_validator("correct_answer")
    @classmethod
    def validate_answer(cls, value):
        if value.upper() not in ["A", "B", "C", "D"]:
            raise ValueError("Correct answer must be A, B, C or D")
        return value.upper()


class QuestionResponse(BaseModel):
    id: int
    exam_id: int
    question_text: str

    option_a: str
    option_b: str
    option_c: str
    option_d: str

    correct_answer: str

    model_config = ConfigDict(from_attributes=True)