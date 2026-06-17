from sqlalchemy.orm import Session
from app.models import Item
from app.schemas import ItemCreate
from app.repository import items as items_repository
from app.exceptions import NotFoundError


def create_item(db: Session, payload: ItemCreate) -> Item:
    return items_repository.create_item(db, payload)


def get_items(db: Session) -> list[Item]:
    return items_repository.get_items(db)


def get_item_by_id(db: Session, item_id: int) -> Item:
    item = items_repository.get_item_by_id(db, item_id)
    if not item:
        raise NotFoundError("Item")
    return item


def update_item(db: Session, item_id: int, payload: ItemCreate) -> Item:
    item = get_item_by_id(db, item_id)
    return items_repository.update_item(db, item, payload)


def delete_item(db: Session, item_id: int) -> None:
    item = get_item_by_id(db, item_id)
    items_repository.delete_item(db, item)