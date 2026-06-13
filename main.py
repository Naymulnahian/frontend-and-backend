from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import engine

from models import Base
from project_models import Project

from auth import router as auth_router
from project_api import router as project_router
from upload_api import router as upload_router

Base.metadata.create_all(
    bind=engine
)


app = FastAPI(
    title="CoPCB API"
)


app.add_middleware(

    CORSMiddleware,

    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000"
    ],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"]
)


app.include_router(
    auth_router
)

app.include_router(
    project_router
)


@app.get("/")
def root():

    return {
        "message": "CoPCB backend running"
    }