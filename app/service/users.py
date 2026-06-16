from authx import TokenPayload
from sqlalchemy.orm import Session
from fastapi import Depends, HTTPException
from app.auth import auth
from app.database import get_db
from app.repository import users as users_repository
from app.schemas import UserCreate, UserResponse

def create_user(db: Session, user: UserCreate) -> UserResponse:
  if users_repository.get_user(db, user.email):
    raise HTTPException(status_code=400, detail="User already exists")

  user = users_repository.create_user(db, user)
  db.commit()
  return UserResponse.model_validate(user)


def get_me(db: Session, token: TokenPayload) -> UserResponse:
  user = users_repository.get_user_by_token(db, token)
  if not user:
    raise HTTPException(status_code=404, detail="User not found")
  return user


def get_current_user(token = Depends(auth.access_token_required), db: Session = Depends(get_db)) -> UserResponse:
    user = users_repository.get_user_by_token(db, token)
    if not user:
        raise HTTPException(status_code=401, detail="Unauthorized")
    return user
    # return {'id': user.id, 'email': user.email, 'password': ''}