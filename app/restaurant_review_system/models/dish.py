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


class Dish(Base):
    __tablename__ = "dishes"

    id = Column(UUID, primary_key=True, default=uuid.uuid4)
    restaurant_id = Column(UUID, ForeignKey("restaurants.id"))
    menu_id = Column(UUID, ForeignKey("menus.id"))
    name = Column(String, nullable=False)
    price = Column(String, nullable=False)
    rating = Column(Float, nullable=True)
    is_active = Column(Boolean, nullable=False, default=True)
    number_of_reviews = Column(Integer, nullable=False, default=0)
    created_at = Column(DateTime, nullable=False, default=datetime.datetime.now)
    updated_at = Column(DateTime, nullable=True)
    deleted_at = Column(DateTime, nullable=True)
    created_by = Column(UUID, nullable=False)
    updated_by = Column(UUID, nullable=True)
    deleted_by = Column(UUID, nullable=True)

    restaurant = relationship("Restaurant", back_populates="dishes")
    menu = relationship("Menu", back_populates="dishes")
    dish_reviews = relationship("DishReview", back_populates="dish")
