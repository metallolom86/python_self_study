from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models import Cat, User
from app.schemas import CatCreate
from app.repository import cats as cats_repository


def create_cat(db: Session, payload: CatCreate, user: User) -> Cat:
    cat = cats_repository.create_cat(db, payload, user.id)
    return cat


def get_cats(db: Session , user: User) -> list[Cat]:
    return cats_repository.get_cats(db. user.id)


def get_cat_by_id(db: Session, cat_id: int, user: User) -> Cat | None:
    cat = cats_repository.get_cat_by_id(db, cat_id)
    if not cat:
        raise HTTPException(status_code=404, detail="cat not found")
    
    if cat.user_id != user.id:
        raise HTTPException(
            status_code=403,
            detail="Access denied"
        )
    
    return cat


def update_cat(db: Session, cat_id: int, payload: CatCreate, user: User) -> Cat:
    cat = cats_repository.get_cat_by_id(db, cat_id)
    if not cat:
        raise HTTPException(
            status_code=404,
            detail="Cat not found"
        )

    if cat.user_id != user.id:
        raise HTTPException(
            status_code=403,
            detail="Access denied"
        )

    return cats_repository.update_cat(
        db,
        cat,
        payload,
    )


def delete_cat(db: Session, cat_id: int, user: User) -> None:
    cat = cats_repository.get_cat_by_id(db, cat_id)
    if not cat:
        raise HTTPException(status_code=404, detail="cat not found")
    
    if cat.user_id != user.id:
        raise HTTPException(
            status_code=403,
            detail="Access denied"
        )

    return cats_repository.delete_cat(db, cat)