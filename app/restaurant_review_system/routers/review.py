from fastapi import APIRouter
from fastapi import Depends
from app.restaurant_review_system.models.session import get_db
from app.restaurant_review_system.services.auth import JWTAuth
from sqlalchemy.orm import Session
from app.restaurant_review_system.routers.DTO.dish_review import (
    DishReviewRegister,
    DishReviewResponse,
)
from app.restaurant_review_system.routers.DTO.restaurant_review import (
    RestaurantReviewRegister,
    RestaurantReviewResponse,
)
from app.restaurant_review_system.repository.review import ReviewRepository
import datetime

review_router = APIRouter(prefix="/review")
review_repo = ReviewRepository()


@review_router.post("/dish")
async def register_dish_review(
    dish_review: DishReviewRegister,
    db: Session = Depends(get_db),
    payload: dict = Depends(JWTAuth.authorize_user("register-dish-review")),
):
    dish_review_dict = dish_review.model_dump()
    dish_review_dict["created_by"] = str(payload["sub"])
    dish_review_dict["created_at"] = datetime.datetime.now()
    dish_review_dict["user_id"] = str(payload["sub"])
    return review_repo.register_dish_review(dish_review_dict, db)


@review_router.get("/", response_model=list[DishReviewResponse])
async def get_user_reviews(
    db: Session = Depends(get_db),
    payload: dict = Depends(JWTAuth.authorize_user("get-user-reviews")),
):
    user_id = str(payload["sub"])
    return review_repo.read_dish_review(user_id, db)
