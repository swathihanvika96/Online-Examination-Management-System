from pydantic import BaseModel, Field, ConfigDict


class ExamCreate(BaseModel):
    title: str
    category: str
    duration: int = Field(..., gt=0)
    is_active: bool = True


class ExamResponse(BaseModel):
    id: int
    title: str
    category: str
    duration: int
    is_active: bool

    model_config = ConfigDict(from_attributes=True)