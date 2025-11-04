from app.restaurant_review_system.models.session import Base
from sqlalchemy import Column, UUID, DateTime, Boolean, ForeignKey
from sqlalchemy.orm import relationship
import datetime
import uuid


class RolePermissionMapping(Base):
    __tablename__ = "role-permission"

    id = Column(UUID, primary_key=True, index=True, default=uuid.uuid4)
    role_id = Column(UUID, ForeignKey("roles.id"))
    permission_id = Column(UUID, ForeignKey("permissions.id"))
    created_at = Column(DateTime, nullable=False, default=datetime.datetime.now)
    updated_at = Column(DateTime, nullable=True)
    deleted_at = Column(DateTime, nullable=True)
    created_by = Column(UUID, nullable=False)
    updated_by = Column(UUID, nullable=True)
    deleted_by = Column(UUID, nullable=True)
    is_active = Column(Boolean, nullable=False, default=True)
    
    roles = relationship("Role", back_populates="role_permissions")
    permissions = relationship("Permission", back_populates="role_permissions")

