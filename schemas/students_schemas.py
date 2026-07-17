from pydantic import BaseModel, ConfigDict, Field

class ClassInfo(BaseModel):
    id: int
    class_code: str
    class_name: str

    model_config = ConfigDict(from_attributes=True)

class StudentResponse(BaseModel):
    id: int
    student_code: str
    full_name: str
    email: str
    classroom: list[ClassInfo]

    model_config = ConfigDict(from_attributes=True)

class StudentRequest(BaseModel):
    student_code: str = Field(min_length=1)
    full_name: str = Field(min_length=1)
    email: str = Field(min_length=1)
    class_id: int = Field(gt=0)
