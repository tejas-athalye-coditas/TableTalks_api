from fastapi import APIRouter
from fastapi import Depends
from app.restaurant_review_system.models.session import get_db
from sqlalchemy.orm import Session
from app.restaurant_review_system.routers.DTO.auth import LoginRequest, ChangePassword
from app.restaurant_review_system.services.auth import JWTAuth
from app.restaurant_review_system.repository.auth import AuthRepository

auth_router = APIRouter()
auth_repo = AuthRepository()


@auth_router.post("/login")
async def login(login_cred: LoginRequest, db: Session = Depends(get_db)):
    user = auth_repo.check_user_exists(login_cred.email, db)
    token = JWTAuth.generate_token(user, db)
    return token


@auth_router.post("/change-password")
async def change_password(
    password_cred: ChangePassword,
    db: Session = Depends(get_db),
    payload: dict = Depends(JWTAuth.authorize_user("change-password")),
):
    user_id = str(payload["sub"])
    return auth_repo.change_password(
        user_id, password_cred.old_password, password_cred.new_password, db
    )


@auth_router.put("/logout")
async def logout(
    db: Session = Depends(get_db),
    payload: dict = Depends(JWTAuth.authorize_user("logout")),
):
    user_id = str(payload["sub"])
    return auth_repo.logout(user_id, db)
