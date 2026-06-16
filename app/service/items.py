from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models import Item
from app.schemas import ItemCreate
from app.repository import items as items_repository


def create_item(db: Session, payload: ItemCreate) -> Item:
    return items_repository.create_item(db, payload)


def get_items(db: Session) -> list[Item]:
    return items_repository.get_items(db)


def get_item_by_id(db: Session, item_id: int) -> Item | None:
    item = items_repository.get_item_by_id(db, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")

    return item


def update_item(db: Session, item_id: int, payload: ItemCreate) -> Item:
    item = items_repository.get_item_by_id(db, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")

    return items_repository.update_item(db, item, payload)


def delete_item(db: Session, item_id: int) -> None:
    item = db.query(Item).filter(Item.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")

    return items_repository.delete_item(db, item)