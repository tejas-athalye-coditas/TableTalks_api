from pydantic import BaseModel, EmailStr
from typing import Optional
from app.restaurant_review_system.routers.DTO.restaurant import RestaurantResponse


class UserRegister(BaseModel):
    name: str
    email: EmailStr
    password: str
    mobile_no: str


class UserResponse(BaseModel):
    id: str
    name: str
    email: EmailStr
    is_active: bool
    role_id: str
    mobile_no: str

    restaurants: list[RestaurantResponse]


class UserUpdate(BaseModel):
    name: Optional[str] = None
    mobile_no: Optional[str] = None
    email: Optional[EmailStr] = None
    is_active: Optional[bool] = None


class CustomerRegister(BaseModel):
    name: str
    email: EmailStr
    password: str
    mobile_no: str
