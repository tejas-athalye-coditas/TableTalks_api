from app.restaurant_review_system.models.restaurant import Restaurant
from app.restaurant_review_system.models.dish_review import DishReview
from sqlalchemy import and_
from sqlalchemy.orm import Session
from app.restaurant_review_system.services.restaurant import RestaurantService
from app.restaurant_review_system.services.review import ReviewService

restaurant_service = RestaurantService()
review_service = ReviewService()


class ReviewRepository:

    def register_dish_review(self, dish_review_dict: dict, db: Session):
        restaurant = (
            db.query(Restaurant)
            .filter(
                and_(
                    Restaurant.id == str(dish_review_dict["restaurant_id"]),
                    Restaurant.is_active,
                )
            )
            .first()
        )
        restaurant = restaurant_service.read_restaurant(restaurant)
        db.add(DishReview(**dish_review_dict))
        db.commit()
        return "Dish Review Added Successfully"

    def read_dish_review(self, user_id: str, db: Session):
        reviews = db.query(DishReview).filter(DishReview.user_id == user_id).all()
        reviews = review_service.get_dish_reviews(reviews)
        return reviews
