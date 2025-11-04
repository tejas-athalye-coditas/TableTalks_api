from fastapi import APIRouter
from fastapi import Depends, HTTPException
from app.restaurant_review_system.models.session import get_db
from app.restaurant_review_system.models.user import User
from app.restaurant_review_system.models.role import Role
from sqlalchemy.orm import Session


class UserRepository:

    def register_owner(self, user_dict: dict, db: Session):
        role = db.query(Role).filter(Role.name == "OWNER").first()
        user_dict["role_id"] = str(role.id)
        db.add(User(**user_dict))
        db.commit()
        return "Owner Added Successfully"

    def sign_up_user(self, user_dict: dict, db: Session):
        role = db.query(Role).filter(Role.name == "USER").first()
        user_dict["role_id"] = str(role.id)
        db.add(User(**user_dict))
        db.commit()
        return "Customer Added Successfully"
