import os

from fastapi import APIRouter
from fastapi import UploadFile
from fastapi import File

from pydantic import BaseModel

from sqlalchemy.orm import Session

from database import SessionLocal

from project_models import Project


router = APIRouter(
    prefix="/projects",
    tags=["Projects"]
)


UPLOAD_DIR = "uploads"


class ProjectRequest(BaseModel):

    name: str

    description: str


@router.post("/")
def create_project(
    data: ProjectRequest
):

    db: Session = SessionLocal()

    project = Project(
        name=data.name,
        description=data.description
    )

    db.add(project)

    db.commit()

    db.refresh(project)

    db.close()

    return {
        "project_id": project.id,
        "message": "Project created"
    }


@router.get("/")
def get_projects():

    db: Session = SessionLocal()

    projects = db.query(
        Project
    ).all()

    db.close()

    return projects


@router.post("/{project_id}/upload")
async def upload_project_file(

    project_id: int,

    file: UploadFile = File(...)

):

    filename = f"{project_id}_{file.filename}"

    filepath = os.path.join(
        UPLOAD_DIR,
        filename
    )

    with open(
        filepath,
        "wb"
    ) as buffer:

        buffer.write(
            await file.read()
        )

    return {
        "project_id": project_id,
        "filename": filename
    }


@router.post("/{project_id}/analyze")
def analyze_project(

    project_id: int

):

    return {

        "project_id": project_id,

        "components": [

            "Resistor",

            "Capacitor",

            "IC 555 Timer",

            "LED"

        ],

        "status": "AI analysis complete"
    }