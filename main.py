from app.restaurant_review_system.utils.router_init import app
from app.restaurant_review_system.seeders.super_admin_seeder import seed_superadmin
from sqlalchemy.orm import Session
from fastapi import Depends
from fastapi.middleware.cors import CORSMiddleware
from app.restaurant_review_system.models.session import get_db

origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root(db: Session = Depends(get_db)):
    seed_superadmin(db)
    return "Review Management System"


# taskkill /IM ngrok.exe /F
