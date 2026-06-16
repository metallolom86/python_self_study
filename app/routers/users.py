from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import Annotated

from app.auth import auth
from app.database import get_db
from app.models import User
from app.schemas import UserResponse
from app.service import users as user_service

router = APIRouter(prefix="/users", tags=["users"])


# @router.get("/me", dependencies=[Depends(auth.access_token_required)], response_model=UserResponse)
# def get_current_user(token = Depends(auth.access_token_required), db: Session = Depends(get_db)):
#   return user_service.get_me(db, token)

@router.get("/me", response_model=UserResponse)
def get_current_user(user: User = Depends(user_service.get_current_user)):
  return UserResponse.model_validate(user)