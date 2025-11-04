from sqlalchemy import Column, String, UUID, Boolean, DateTime, ForeignKey
import uuid
from app.restaurant_review_system.models.session import Base
import datetime
from sqlalchemy.orm import relationship


class User(Base):
    __tablename__ = "users"

    id = Column(UUID, primary_key=True, default=uuid.uuid4)
    name = Column(String, nullable=False)
    created_at = Column(DateTime, nullable=False, default=datetime.datetime.now)
    updated_at = Column(DateTime, nullable=True)
    deleted_at = Column(DateTime, nullable=True)
    created_by = Column(UUID, nullable=True)
    updated_by = Column(UUID, nullable=True)
    deleted_by = Column(UUID, nullable=True)
    email = Column(String, unique=True)
    password = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    role_id = Column(UUID, ForeignKey("roles.id"))
    mobile_no = Column(String, nullable=True)

    role = relationship("Role", back_populates="users")
    user_permissions = relationship("UserPermissionMapping", back_populates="users")
    restaurants = relationship("Restaurant", back_populates="owner")
    dish_reviews = relationship("DishReview", back_populates="user")
    restaurant_reviews = relationship("RestaurantReview", back_populates="user")
