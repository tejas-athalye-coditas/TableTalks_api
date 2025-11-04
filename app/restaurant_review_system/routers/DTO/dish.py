from pydantic import BaseModel
from typing import Optional


class DishRegister(BaseModel):
    name: str
    price: str


class DishResponse(BaseModel):
    name: str
    price: str
    rating: Optional[str] = None
    number_of_reviews: int


class DishUpdate(BaseModel):
    name: Optional[str] = None
    price: Optional[str] = None
