from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import Annotated

from app.database import get_db
from app.schemas import ItemCreate, ItemResponse
from app.service import items as item_service

router = APIRouter(prefix="/items", tags=["items"])

#Annotated[ItemCreate, Depends()]

@router.post("", response_model=ItemResponse)
def create_item(item: ItemCreate, db: Session = Depends(get_db)):
    return item_service.create_item(db, item)


@router.get("", response_model=list[ItemResponse])
def get_items(db: Session = Depends(get_db)):
    return item_service.get_items(db)


@router.get("/{item_id}", response_model=ItemResponse)
def get_item(item_id: int, db: Session = Depends(get_db)):
    return item_service.get_item_by_id(db, item_id)


@router.put("/{item_id}", response_model=ItemResponse)
def update_item(item_id: int, payload: ItemCreate, db: Session = Depends(get_db)):
    return item_service.update_item(db, item_id, payload)


@router.delete("/{item_id}", response_model=dict)
def delete_item(item_id: int, db: Session = Depends(get_db)):
    return item_service.delete_item(db, item_id)
