from sqlalchemy.orm import Session
from fastapi import Depends
from app.auth import auth
from app.database import get_db
from app.models import User
from app.repository import users as users_repository
from app.exceptions import ConflictError, UnauthorizedError


def get_current_user(
    token=Depends(auth.access_token_required),
    db: Session = Depends(get_db)
) -> User:
    user = users_repository.get_user_by_token(db, token)
    if not user:
        raise UnauthorizedError("User not found")
    return user


def create_user(db: Session, user_data) -> User:
    if users_repository.get_user(db, user_data.email):
        raise ConflictError("User")
    return users_repository.create_user(db, user_data)