# app-2-2-4\routers\users_controller.py

from fastapi import APIRouter
from dtos import CreateItemDto, UpdateItemDto, OrderItemDto, CreateOrderDto, UserRegisterDto

router = APIRouter()

@router.post("/users/register")
def userRegister():
    return {"message":"user register stub"}

@router.get("/users/{userId}")
def getUser(userId: int):
    return {"message": f"get user stub, userId={userId}"}
