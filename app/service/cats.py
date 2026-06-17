from sqlalchemy.orm import Session
from app.models import Cat, User
from app.schemas import CatCreate
from app.repository import cats as cats_repository
from app.exceptions import ForbiddenError, NotFoundError


def _check_cat_ownership(cat: Cat, user: User) -> None:
    if cat.user_id != user.id:
        raise ForbiddenError()


def create_cat(db: Session, payload: CatCreate, user: User) -> Cat:
    return cats_repository.create_cat(db, payload, user.id)


def get_cats(db: Session, user: User) -> list[Cat]:
    return cats_repository.get_cats(db, user.id)


def get_cat_by_id(db: Session, cat_id: int, user: User) -> Cat:
    cat = cats_repository.get_cat_by_id(db, cat_id)
    if not cat:
        raise NotFoundError("Cat")
    _check_cat_ownership(cat, user)
    return cat


def update_cat(db: Session, cat_id: int, payload: CatCreate, user: User) -> Cat:
    cat = cats_repository.get_cat_by_id(db, cat_id)
    if not cat:
        raise NotFoundError("Cat")
    _check_cat_ownership(cat, user)
    return cats_repository.update_cat(db, cat, payload)


def delete_cat(db: Session, cat_id: int, user: User) -> None:
    cat = cats_repository.get_cat_by_id(db, cat_id)
    if not cat:
        raise NotFoundError("Cat")
    _check_cat_ownership(cat, user)
    cats_repository.delete_cat(db, cat)