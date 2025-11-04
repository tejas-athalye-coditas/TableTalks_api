from pydantic import BaseModel
from typing import Optional
from app.restaurant_review_system.routers.DTO.dish import DishResponse


class MenuRegister(BaseModel):
    category: str


class MenuResponse(BaseModel):
    category: str
    is_active: bool

    dishes: list[DishResponse]


class MenuUpdate(BaseModel):
    category: Optional[str] = None
    is_active: Optional[bool] = None
