from fastapi import APIRouter
from fastapi import Depends
from app.restaurant_review_system.models.session import get_db
from sqlalchemy.orm import Session
from app.restaurant_review_system.routers.DTO.restaurant import (
    RestaurantRegister,
    RestaurantResponse,
    RestaurantUpdate,
)
from app.restaurant_review_system.services.auth import JWTAuth
import datetime
from app.restaurant_review_system.repository.restaurant import RestaurantRepository

restaurant_router = APIRouter(prefix="/restaurant")
restaurant_repo = RestaurantRepository()


@restaurant_router.post("/")
async def register_restaurant(
    restaurant: RestaurantRegister,
    db: Session = Depends(get_db),
    payload: dict = Depends(JWTAuth.authorize_user("register-restaurant")),
):  # register-restaurant
    restaurant_dict = restaurant.model_dump()
    restaurant_dict["created_by"] = str(payload["sub"])
    restaurant_dict["created_at"] = datetime.datetime.now()
    restaurant_dict["owner_id"] = str(payload["sub"])
    return restaurant_repo.register_restaurant(restaurant_dict, db)


@restaurant_router.get("/all", response_model=list[RestaurantResponse])
async def get_all_restaurant(
    db: Session = Depends(get_db),
):  # get-all-restaurant
    return restaurant_repo.read_all_restaurants(db)


@restaurant_router.get("/{restaurant_id}")
async def get_restaurant(
    restaurant_id: str,
    db: Session = Depends(get_db),
):  # get-restaurants
    return restaurant_repo.read_restaurant_by_id(restaurant_id, db)


@restaurant_router.get("/", response_model=list[RestaurantResponse])
async def get_restaurants(
    db: Session = Depends(get_db),
    payload: dict = Depends(JWTAuth.authorize_user("get-restaurants")),
):  # get-restaurants
    owner_id = str(payload["sub"])
    return restaurant_repo.read_restaurants(owner_id, db)


@restaurant_router.get("/categories/{restaurant_id}")
async def get_categories(
    restaurant_id: str,
    db: Session = Depends(get_db),
    payload: dict = Depends(JWTAuth.authorize_user("get-categories")),
):
    categories = restaurant_repo.get_categories(restaurant_id, db)
    return categories


@restaurant_router.get("/categories/{restaurant_id}/{category_id}")
async def get_dished(
    restaurant_id: str,
    category_id: str,
    db: Session = Depends(get_db),
    payload: dict = Depends(JWTAuth.authorize_user("get-dishes")),
):
    dishes = restaurant_repo.get_dishes(restaurant_id, category_id, db)
    return dishes
