from sqlalchemy.orm import Session
from authx import TokenPayload
from app.models import User
from app.schemas import UserCreate
from app.utils.password import hash_password


def get_user(db: Session, email: str) -> User | None:
    return db.query(User).filter(User.email == email).first()


def get_user_by_id(db: Session, user_id: int) -> User | None:
    return db.query(User).filter(User.id == user_id).first()


def create_user(db: Session, user: UserCreate) -> User:
    db_user = User(
        email=user.email,
        password=hash_password(user.password)
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def get_user_by_token(db: Session, token: TokenPayload) -> User | None:
    user_id = int(token.sub)
    return get_user_by_id(db, user_id)