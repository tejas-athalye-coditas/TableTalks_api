from app.restaurant_review_system.models.session import Base
from sqlalchemy import Column, String, UUID, DateTime, Boolean, ForeignKey
from sqlalchemy.orm import relationship
import datetime
import uuid


class Permission(Base):
    __tablename__ = "permissions"

    id = Column(UUID, primary_key=True, index=True, default=uuid.uuid4)
    name = Column(String, nullable=False)
    created_at = Column(DateTime, nullable=False, default=datetime.datetime.now)
    updated_at = Column(DateTime, nullable=True)
    deleted_at = Column(DateTime, nullable=True)
    created_by = Column(UUID, nullable=False)
    updated_by = Column(UUID, nullable=True)
    deleted_by = Column(UUID, nullable=True)
    is_active = Column(Boolean, nullable=False, default=True)
    
    role_permissions = relationship(
        "RolePermissionMapping", back_populates="permissions"
    )
    user_permissions = relationship(
        "UserPermissionMapping", back_populates="permissions"
    )