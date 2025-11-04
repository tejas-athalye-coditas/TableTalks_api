from sqlalchemy import (
    Column,
    String,
    UUID,
    DateTime,
    ForeignKey,
    Float,
    Integer,
)
import uuid
from app.restaurant_review_system.models.session import Base
import datetime
from sqlalchemy.orm import relationship


class DishReview(Base):
    __tablename__ = "dish-reviews"

    id = Column(UUID, primary_key=True, default=uuid.uuid4)
    restaurant_id = Column(UUID, ForeignKey("restaurants.id"))
    menu_id = Column(UUID, ForeignKey("menus.id"))
    user_id = Column(UUID, ForeignKey("users.id"), nullable=True)
    dish_id = Column(UUID, ForeignKey("dishes.id"), nullable=True)
    rating = Column(Float, nullable=True)
    quantity = Column(Integer, nullable=True)
    message = Column(String, nullable=True)
    created_at = Column(DateTime, nullable=False, default=datetime.datetime.now)
    updated_at = Column(DateTime, nullable=True)
    deleted_at = Column(DateTime, nullable=True)
    created_by = Column(UUID, nullable=False)
    updated_by = Column(UUID, nullable=True)
    deleted_by = Column(UUID, nullable=True)

    restaurant = relationship("Restaurant", back_populates="dish_reviews")
    menu = relationship("Menu", back_populates="dish_reviews")
    user = relationship("User", back_populates="dish_reviews")
    dish = relationship("Dish", back_populates="dish_reviews")
