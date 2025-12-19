# app-2-2-4\routers\items_controller.py

from fastapi import APIRouter
from dtos import (CreateItemDto,
                  UpdateItemDto,
                  OrderItemDto,
                  CreateOrderDto,
                  UserRegisterDto)

router = APIRouter()


@router.post("/items")
def addItems(payload: CreateItemDto):
    return {"message": f"payload={payload}"}



@router.get("/items")
def listItems():
    return {"message": "items list stub"}


@router.get("/items/{itemId}")
def getItem(itemId: int):
    return {"message": f"get item stub, itemId={itemId}"}


@router.put("/items/{itemId}")
def updateItem(itemId: int, payload: UpdateItemDto):
    return {
        "message": "update stub",
        "itemId": itemId,
        "payload": payload
    }

