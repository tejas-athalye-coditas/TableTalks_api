from sqlalchemy import (
    Column,
    String,
    UUID,
    Boolean,
    DateTime,
    ForeignKey,
    Float,
    Integer,
)
import uuid
from app.restaurant_review_system.models.session import Base
import datetime
from sqlalchemy.orm import relationship


class Restaurant(Base):
    __tablename__ = "restaurants"

    id = Column(UUID, primary_key=True, default=uuid.uuid4)
    name = Column(String, nullable=False)
    owner_id = Column(UUID, ForeignKey("users.id"))
    location = Column(String, nullable=True)
    is_active = Column(Boolean, nullable=False, default=True)
    image_url = Column(String, nullable=False)
    contact_no = Column(String, nullable=False)
    created_at = Column(DateTime, nullable=False, default=datetime.datetime.now)
    updated_at = Column(DateTime, nullable=True)
    deleted_at = Column(DateTime, nullable=True)
    created_by = Column(UUID, nullable=False)
    updated_by = Column(UUID, nullable=True)
    deleted_by = Column(UUID, nullable=True)
    rating = Column(Float, nullable=True)
    revenue = Column(Integer, nullable=True)

    owner = relationship("User", back_populates="restaurants")
    dish_reviews = relationship("DishReview", back_populates="restaurant")
    restaurant_reviews = relationship("RestaurantReview", back_populates="restaurant")
    menu = relationship("Menu", back_populates="restaurant")
    dishes = relationship("Dish", back_populates="restaurant")
