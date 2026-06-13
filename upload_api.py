import os

from fastapi import APIRouter
from fastapi import UploadFile
from fastapi import File


router = APIRouter(
    prefix="/upload",
    tags=["Upload"]
)


UPLOAD_DIR = "uploads"


@router.post("/")
async def upload_file(

    file: UploadFile = File(...)

):

    filepath = os.path.join(
        UPLOAD_DIR,
        file.filename
    )

    with open(
        filepath,
        "wb"
    ) as buffer:

        buffer.write(
            await file.read()
        )

    return {
        "filename": file.filename
    }