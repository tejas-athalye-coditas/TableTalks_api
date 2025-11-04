from fastapi import FastAPI
from app.restaurant_review_system.routers.auth import auth_router
from app.restaurant_review_system.routers.user import user_router
from app.restaurant_review_system.routers.restaurant import restaurant_router
from app.restaurant_review_system.routers.review import review_router


app = FastAPI()
app.include_router(auth_router, tags=["Authorization"])
app.include_router(user_router, tags=["User"])
app.include_router(restaurant_router, tags=["Restaurant"])
app.include_router(review_router, tags=["Reviews"])
