from fastapi import APIRouter

router = APIRouter()


@router.get("/students")
def get_students():

    students = [
        {
            "id": 1,
            "name": "Ramya",
            "department": "CSE"
        },
        {
            "id": 2,
            "name": "Student2",
            "department": "ECE"
        }
    ]

    return students