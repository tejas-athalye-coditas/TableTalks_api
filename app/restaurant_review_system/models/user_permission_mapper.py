from app.restaurant_review_system.models.session import Base
from sqlalchemy import Column, UUID, DateTime, Boolean, ForeignKey
from sqlalchemy.orm import relationship
import datetime


class UserPermissionMapping(Base):
    __tablename__ = "user-permission"

    id = Column(UUID, primary_key=True, index=True)
    user_id = Column(UUID, ForeignKey("users.id"))
    permission_id = Column(UUID, ForeignKey("permissions.id"))
    created_at = Column(DateTime, nullable=False, default=datetime.datetime.now)
    updated_at = Column(DateTime, nullable=True)
    deleted_at = Column(DateTime, nullable=True)
    created_by = Column(UUID, nullable=False)
    updated_by = Column(UUID, nullable=True)
    deleted_by = Column(UUID, nullable=True)
    is_granted = Column(Boolean, nullable=False, default=True)

    users = relationship("User", back_populates="user_permissions")
    permissions = relationship("Permission", back_populates="user_permissions")
