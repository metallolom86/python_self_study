from sqlalchemy.orm import Session

from app.models import Cat
from app.schemas import CatCreate


def create_cat(db: Session, payload: CatCreate, user_id: int) -> Cat:
    cat = Cat(name=payload.name, color=payload.color, user_id=user_id)
    db.add(cat)
    db.flush()
    db.commit()
    return cat


def get_cat_by_id(db: Session, cat_id: int) -> Cat | None:
    cat = db.query(Cat).filter(Cat.id == cat_id).first()
    return cat


def update_cat(db: Session, cat: Cat, payload: CatCreate) -> Cat:
    cat.name = payload.name
    cat.color = payload.color
    db.commit()
    db.refresh(cat)
    return cat


def delete_cat(db: Session, cat: Cat):
    db.delete(cat)
    db.commit()
    return {"status": "deleted"}


def get_cats(db: Session, user_id: int) -> list[Cat]:
  return db.query(Cat).filter(Cat.user_id == user_id).all()