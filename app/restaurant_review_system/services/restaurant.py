from app.restaurant_review_system.models.restaurant import Restaurant
from app.restaurant_review_system.models.menu import Menu
from app.restaurant_review_system.models.dish import Dish
from fastapi import HTTPException, Depends
from sqlalchemy import and_
from app.restaurant_review_system.models.session import get_db
from sqlalchemy.orm import Session
from app.restaurant_review_system.utils.http_constants import HttpConstants


class RestaurantService:

    def read_restaurant(self, restaurant: Restaurant):
        if not restaurant:
            raise HTTPException(
                status_code=404, detail=HttpConstants.HTTP_404_RESTAURANT
            )
        return restaurant

    def read_categories(self, categories: list[Menu]):
        if not categories:
            raise HTTPException(status_code=404, detail=HttpConstants.HTTP_404_MENU)
        category_list = []
        category_dict = {}
        for category in categories:
            category_dict = {}
            category_dict["id"] = category.id
            category_dict["category"] = category.category
            category_list.append(category_dict)
        return category_list

    def read_dishes(self, dishes: list[Dish]):
        if not dishes:
            raise HTTPException(status_code=404, detail=HttpConstants.HTTP_404_DISH)
        dish_list = []
        dish_dict = {}
        for dish in dishes:
            dish_dict = {}
            dish_dict["id"] = dish.id
            dish_dict["name"] = dish.name
            dish_list.append(dish_dict)
        return dish_list
