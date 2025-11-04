from pydantic import BaseModel, UUID4
from typing import Optional
from app.restaurant_review_system.routers.DTO.dish_review import DishReviewResponse
from app.restaurant_review_system.routers.DTO.restaurant_review import (
    RestaurantReviewResponse,
)
from app.restaurant_review_system.routers.DTO.menu import MenuResponse


class RestaurantRegister(BaseModel):
    name: str
    image_url: str
    contact_no: str
    location: str


class RestaurantResponse(BaseModel):
    id: UUID4
    name: str
    image_url: str
    contact_no: str
    rating: Optional[float] = None
    is_active: bool
    location: str
    revenue: Optional[int] = None

    dish_reviews: list[DishReviewResponse]
    restaurant_reviews: list[RestaurantReviewResponse]
    menu: list[MenuResponse]


class RestaurantUpdate(BaseModel):
    name: Optional[str] = None
    image_url: Optional[str] = None
    contact_no: Optional[str] = None
    location: Optional[str] = None
    is_active: Optional[bool] = None
