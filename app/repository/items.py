from sqlalchemy.orm import Session

from app.models import Item
from app.schemas import ItemCreate


def create_item(db: Session, payload: ItemCreate) -> Item:
    item = Item(name=payload.name, description=payload.description)
    db.add(item)
    db.commit()
    return item


def get_item_by_id(db: Session, item_id: int) -> Item | None:
    item = db.query(Item).filter(Item.id == item_id).first()
    return item


def update_item(db: Session, item: Item, payload: ItemCreate) -> Item:
    item.name = payload.name
    item.description = payload.description
    db.commit()
    db.refresh(item)
    return item


def delete_item(db: Session, item: Item):
    db.delete(item)
    db.commit()
    return {"status": "deleted"}


def get_items(db: Session) -> list[Item]:
  return db.query(Item).all()
