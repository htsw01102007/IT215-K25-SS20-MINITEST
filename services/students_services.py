from fastapi import HTTPException
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session, joinedload

from models import students_models
from schemas.students_schemas import StudentRequest


def get_student_detail_service(db: Session, student_id: int):
    student = (
        db.query(students_models)
        .options(joinedload(students_models.packages))
        .filter(students_models.id == student_id)
        .first()
    )

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found.")

    return student

