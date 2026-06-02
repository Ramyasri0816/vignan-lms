from fastapi import APIRouter, UploadFile, File
import shutil

router = APIRouter()


@router.post("/upload-assignment")
def upload_assignment(
    file: UploadFile = File(...)
):

    file_path = f"uploads/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return {
        "message": "Assignment uploaded successfully",
        "filename": file.filename
    }