from sqlalchemy import Column, String, UUID, Boolean, DateTime, ForeignKey
import uuid
from app.restaurant_review_system.models.session import Base
import datetime
from sqlalchemy.orm import relationship


class Menu(Base):
    __tablename__ = "menus"

    id = Column(UUID, primary_key=True, default=uuid.uuid4)
    restaurant_id = Column(UUID, ForeignKey("restaurants.id"))
    category = Column(String, nullable=True)
    is_active = Column(Boolean, nullable=False, default=True)
    created_at = Column(DateTime, nullable=False, default=datetime.datetime.now)
    updated_at = Column(DateTime, nullable=True)
    deleted_at = Column(DateTime, nullable=True)
    created_by = Column(UUID, nullable=False)
    updated_by = Column(UUID, nullable=True)
    deleted_by = Column(UUID, nullable=True)

    dish_reviews = relationship("DishReview", back_populates="menu")
    restaurant = relationship("Restaurant", back_populates="menu")
    dishes = relationship("Dish", back_populates="menu")
