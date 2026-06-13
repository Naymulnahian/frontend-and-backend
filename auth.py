from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from database import SessionLocal
from models import User


router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)


class RegisterRequest(BaseModel):
    name: str
    email: str
    password: str
    role: str


class LoginRequest(BaseModel):
    email: str
    password: str


@router.post("/register")
def register(data: RegisterRequest):

    db: Session = SessionLocal()

    user = User(
        name=data.name,
        email=data.email,
        password=data.password,
        role=data.role
    )

    db.add(user)
    db.commit()

    db.close()

    return {
        "message": "User created"
    }


@router.post("/login")
def login(data: LoginRequest):

    db: Session = SessionLocal()

    user = db.query(User).filter(
        User.email == data.email
    ).first()

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid email"
        )

    if user.password != data.password:
        raise HTTPException(
            status_code=401,
            detail="Invalid password"
        )

    return {
        "token": "copcb-real-token",
        "user": user.name
    }