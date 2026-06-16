from authx import TokenPayload
from sqlalchemy.orm import Session
from app.models import User
from app.schemas import UserCreate
import bcrypt

def hash_password(password: str) -> str:
    return bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")


def get_user(db: Session, email: str) -> User | None:
    user = db.query(User).filter(User.email == email).scalar()
    return user


def create_user(db: Session, user: UserCreate) -> User:
    user = User(email =user.email, password = hash_password(user.password))
    db.add(user)
    db.flush()
    return user


# def login(db: Session, user: UserCreate) -> User | None:
#     user = db.query(User).filter(User.email == user.email).scalar()
#     return user

def get_user_by_token(db: Session, token: TokenPayload) -> User | None:
    user_id = int(token.sub)
    user = db.query(User).filter(User.id == user_id).first()
    return user