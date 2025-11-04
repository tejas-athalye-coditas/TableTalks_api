from fastapi import APIRouter
from fastapi import Depends, HTTPException
from app.restaurant_review_system.models.session import get_db
from app.restaurant_review_system.models.user import User
from sqlalchemy.orm import Session
from app.restaurant_review_system.utils.http_constants import HttpConstants
from app.restaurant_review_system.utils.pass_hashing import HashUtil
from sqlalchemy import and_


class AuthRepository:

    def check_user_exists(self, email: str, db: Session):
        db_user = (
            db.query(User).filter(and_(User.email == email, User.is_active)).first()
        )
        if not db_user:
            raise HTTPException(status_code=404, detail=HttpConstants.HTTP_404_USER)
        return db_user

    def logout(self, user_id: str, db: Session):
        db_user = (
            db.query(User).filter(and_(User.id == user_id, User.is_active)).first()
        )
        db_user.is_active = False
        db.commit()
        return "Logout Successful"

    def change_password(
        self, user_id: str, old_password: str, new_password: str, db: Session
    ):
        old_password_hash = HashUtil.hash_password(old_password)
        user = db.query(User).filter(and_(User.id == user_id, User.is_active)).first()
        if not user:
            raise HTTPException(status_code=404, detail=HttpConstants.HTTP_404_USER)

        if not user.password == old_password_hash:
            raise HTTPException(status_code=401, detail=HttpConstants.HTTP_401_RESPONSE)

        user.password = HashUtil.hash_password(new_password)
        db.commit()
        return "Password Changed Successfully"
