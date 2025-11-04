from sqlalchemy import Column, String, UUID, Boolean, DateTime, ForeignKey, Float
import uuid
from app.restaurant_review_system.models.session import Base
import datetime
from sqlalchemy.orm import relationship


class RestaurantReview(Base):
    __tablename__ = "restaurant-reviews"

    id = Column(UUID, primary_key=True, default=uuid.uuid4)
    restaurant_id = Column(UUID, ForeignKey("restaurants.id"))
    user_id = Column(UUID, ForeignKey("users.id"), nullable=True)
    food = Column(Float, nullable=True)
    ambience = Column(Float, nullable=True)
    service = Column(Float, nullable=True)
    cleanliness = Column(Float, nullable=True)
    created_at = Column(DateTime, nullable=False, default=datetime.datetime.now)
    updated_at = Column(DateTime, nullable=True)
    deleted_at = Column(DateTime, nullable=True)
    created_by = Column(UUID, nullable=False)
    updated_by = Column(UUID, nullable=True)
    deleted_by = Column(UUID, nullable=True)

    restaurant = relationship("Restaurant", back_populates="restaurant_reviews")
    user = relationship("User", back_populates="restaurant_reviews")
