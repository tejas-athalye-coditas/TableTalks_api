from pydantic import BaseModel, UUID4
from typing import Optional


class DishReviewRegister(BaseModel):
    restaurant_id: UUID4
    menu_id: UUID4
    dish_id: UUID4
    quantity: int
    message: str
    rating: float


class DishReviewResponse(BaseModel):
    rating: Optional[float] = None
    message: Optional[str] = None
