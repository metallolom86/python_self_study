from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.schemas import CatCreate, CatResponse
from app.service import cats as cats_service
from app.service import users as user_service

router = APIRouter(prefix="/cats", tags=["cats"])


@router.post("", response_model=CatResponse)
def create_cat(
    cat: CatCreate,
    user: User = Depends(user_service.get_current_user),
    db: Session = Depends(get_db)
):
    return cats_service.create_cat(db, cat, user)


@router.get("", response_model=list[CatResponse])
def get_cats(
    db: Session = Depends(get_db),
    user: User = Depends(user_service.get_current_user)
):
    return cats_service.get_cats(db, user)


@router.get("/{cat_id}", response_model=CatResponse)
def get_cat(
    cat_id: int,
    user: User = Depends(user_service.get_current_user),
    db: Session = Depends(get_db)
):
    return cats_service.get_cat_by_id(db, cat_id, user)


@router.put("/{cat_id}", response_model=CatResponse)
def update_cat(
    cat_id: int,
    payload: CatCreate,
    user: User = Depends(user_service.get_current_user),
    db: Session = Depends(get_db)
):
    return cats_service.update_cat(db, cat_id, payload, user)


@router.delete("/{cat_id}")
def delete_cat(
    cat_id: int,
    user: User = Depends(user_service.get_current_user),
    db: Session = Depends(get_db)
):
    cats_service.delete_cat(db, cat_id, user)
    return {"message": "Cat deleted successfully"}