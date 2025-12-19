# app-2-2-4\dtos.py

from pydantic import BaseModel, Field
from typing import Annotated, List, Optional


class CreateItemDto(BaseModel):
    name: str = Field(..., min_length=2, description="Название товара")
    price: float = Field(..., ge=0)
    tags: Optional[List[str]] = None

class UpdateItemDto(BaseModel):
    name: Optional[str] = Field(None, min_length=2, description="Название товара")
    price: Optional[float] = Field(None, ge=0)
    tags: Optional[List[str]] = None

class UserRegisterDto(BaseModel):
    email: str = Field(..., min_length=5, description="емейл юзера")
    password: str = Field(..., min_length=6, description="пароль от аккаунта юзера")

class OrderItemDto(BaseModel):
    itemId: int = Field(..., ge=1)
    quantity: int = Field(..., ge=1)

class CreateOrderDto(BaseModel):
    userId: int = Field(..., ge=1)
    items: List[OrderItemDto] = Field(..., min_length=1, description="Список позиций")


