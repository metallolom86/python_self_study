from sqlalchemy.orm import Session
from app.models import User
from app.repository import users as user_repository
from app.schemas import UserCreate, LoginResponse
from app.auth import auth
from app.exceptions import ConflictError, UnauthorizedError
from app.utils.password import verify_password


def register(db: Session, user_data: UserCreate) -> User:
    if user_repository.get_user(db, user_data.email):
        raise ConflictError("User")
    return user_repository.create_user(db, user_data)


def login(db: Session, credentials: UserCreate) -> LoginResponse:
    user = user_repository.get_user(db, credentials.email)
    
    if not user or not verify_password(credentials.password, user.password):
        raise UnauthorizedError("Incorrect email or password")
    
    token = auth.create_access_token(uid=str(user.id))
    return LoginResponse(access_token=token)