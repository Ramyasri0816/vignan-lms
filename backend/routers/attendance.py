from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from datetime import date

from database.connection import SessionLocal
from database.models import Attendance

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/mark-attendance")
def mark_attendance(
    student_id: int,
    subject: str,
    status: str,
    db: Session = Depends(get_db)
):

    attendance = Attendance(
        student_id=student_id,
        subject=subject,
        status=status,
        date=date.today()
    )

    db.add(attendance)
    db.commit()

    return {
        "message": "Attendance marked successfully"
    }


@router.get("/attendance")
def get_attendance(
    db: Session = Depends(get_db)
):

    attendance = db.query(Attendance).all()

    return attendance