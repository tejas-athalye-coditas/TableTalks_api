from fastapi import APIRouter
from fastapi import Depends
from app.restaurant_review_system.models.session import get_db
from sqlalchemy.orm import Session
from app.restaurant_review_system.routers.DTO.user import (
    UserRegister,
    UserResponse,
    UserUpdate,
    CustomerRegister,
)
from app.restaurant_review_system.services.auth import JWTAuth
import datetime
from app.restaurant_review_system.repository.user import UserRepository


user_router = APIRouter(prefix="/user")
user_repo = UserRepository()


@user_router.post("/")
async def register_user(
    user: UserRegister,
    db: Session = Depends(get_db),
    payload: dict = Depends(JWTAuth.authorize_user("register-owner")),
):  # register-owner
    user_dict = user.model_dump()
    user_dict["created_by"] = str(payload["sub"])
    user_dict["created_at"] = datetime.datetime.now()
    return user_repo.register_owner(user_dict, db)


@user_router.post("/sign-up")
async def sign_up(user: CustomerRegister, db: Session = Depends(get_db)):
    user_dict = user.model_dump()
    user_dict["created_at"] = datetime.datetime.now()
    return user_repo.sign_up_user(user_dict, db)
