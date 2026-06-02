from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.connection import SessionLocal
from database.models import Course

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/add-course")
def add_course(
    course_name: str,
    faculty_name: str,
    db: Session = Depends(get_db)
):

    course = Course(
        course_name=course_name,
        faculty_name=faculty_name
    )

    db.add(course)
    db.commit()

    return {
        "message": "Course added successfully"
    }


@router.get("/courses")
def get_courses(db: Session = Depends(get_db)):

    courses = db.query(Course).all()

    return courses