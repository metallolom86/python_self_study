from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import Annotated

from app.database import get_db
from app.models import User
from app.schemas import UserCreate, LoginResponse, UserResponse
from app.service import auth as auth_service

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/login", response_model=LoginResponse)
def login(payload: UserCreate, db: Session = Depends(get_db)):
   return auth_service.login(db, payload)


@router.post("/register", response_model=UserResponse)
def register(payload: UserCreate, db: Session = Depends(get_db)):
  return auth_service.register(db, payload)