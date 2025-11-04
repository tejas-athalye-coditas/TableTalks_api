from app.restaurant_review_system.models.restaurant import Restaurant
from app.restaurant_review_system.models.dish import Dish
from app.restaurant_review_system.models.menu import Menu
from sqlalchemy import and_
from sqlalchemy.orm import Session
from app.restaurant_review_system.services.restaurant import RestaurantService

restaurant_service = RestaurantService()


class RestaurantRepository:

    def register_restaurant(self, restaurant_dict: dict, db: Session):
        db.add(Restaurant(**restaurant_dict))
        db.commit()
        return "Restaurant Added Successfully"

    def read_all_restaurants(self, db: Session):
        restaurants = db.query(Restaurant).filter(Restaurant.is_active).all()
        return restaurant_service.read_restaurant(restaurants)

    def read_restaurants(self, owner_id: str, db: Session):
        restaurants = (
            db.query(Restaurant)
            .filter(and_(Restaurant.owner_id == owner_id, Restaurant.is_active))
            .all()
        )
        return restaurant_service.read_restaurant(restaurants)

    def read_restaurant_by_id(self, restaurant_id: str, db: Session):
        restaurant = (
            db.query(Restaurant)
            .filter(and_(Restaurant.id == restaurant_id, Restaurant.is_active))
            .all()
        )
        return restaurant_service.read_restaurant(restaurant)

    def get_categories(self, restaurant_id: str, db: Session):
        categories = (
            db.query(Menu)
            .filter(and_(Menu.is_active, Menu.restaurant_id == restaurant_id))
            .all()
        )

        return restaurant_service.read_categories(categories)

    def get_dishes(self, restaurant_id: str, category_id: str, db: Session):
        dishes = db.query(Dish).filter(
            and_(Dish.restaurant_id == restaurant_id, Dish.menu_id == category_id)
        ).all()
        
        return restaurant_service.read_dishes(dishes)
