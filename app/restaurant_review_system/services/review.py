from app.restaurant_review_system.models.restaurant import Restaurant
from app.restaurant_review_system.models.dish_review import DishReview
from fastapi import HTTPException, Depends
from sqlalchemy import and_
from app.restaurant_review_system.models.session import get_db
from sqlalchemy.orm import Session
from app.restaurant_review_system.utils.http_constants import HttpConstants


class ReviewService:

    def get_dish_reviews(self, reviews: list[DishReview]):
        if not reviews:
            raise HTTPException(status_code=404, detail=HttpConstants.HTTP_404_REVIEW)
        return reviews
