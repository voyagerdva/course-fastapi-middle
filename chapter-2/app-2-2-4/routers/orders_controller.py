# app-2-2-4\routers\orders_controller.py

from fastapi import APIRouter
from dtos import CreateItemDto, UpdateItemDto, OrderItemDto, CreateOrderDto, UserRegisterDto


router = APIRouter()

@router.post("/orders")
def createOrder():
    return {"message": "create order sbub"}

@router.get("/orders/{orderId}")
def getOrder(orderId: int):
    return {"message": f"get order stub, orderId={orderId}"}

@router.get("/orders")
def listOrders():
    return {"message": "orders list stub"}
