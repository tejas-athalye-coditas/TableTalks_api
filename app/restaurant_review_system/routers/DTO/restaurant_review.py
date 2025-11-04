from pydantic import BaseModel
from typing import Optional



class RestaurantReviewRegister(BaseModel):
    food: float
    ambience: float
    service: float
    cleanliness: float


class RestaurantReviewResponse(BaseModel):
    food: Optional[float] = None
    ambience: Optional[float] = None
    service: Optional[float] = None
    cleanliness: Optional[float] = None
