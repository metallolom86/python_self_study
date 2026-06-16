from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models import User
from app.repository import users as user_repository
from app.schemas import UserCreate, UserResponse
from app.auth import auth
import bcrypt

def verify_password(password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw(
        password.encode("utf-8"),
        hashed_password.encode("utf-8")
    )

def login(db: Session, credentials: UserCreate) -> UserResponse:
  user = user_repository.get_user(db, credentials.email)
  if user and verify_password(credentials.password, user.password):
    token = auth.create_access_token(uid=str(user.id))
    return { "access_token": token }
  raise HTTPException(status_code=401, detail="Incorrect username or password")

def register(db: Session, user: UserCreate) -> UserResponse:
  if user_repository.get_user(db, user.email):
    raise HTTPException(status_code=400, detail="User already exists")

  user = user_repository.create_user(db, user)
  db.commit()
  db.refresh(user)
  return user