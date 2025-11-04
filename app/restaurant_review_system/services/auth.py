from app.restaurant_review_system.models.user import User
from datetime import datetime, timedelta
from fastapi import HTTPException, Depends
from sqlalchemy import and_
import jwt
from app.restaurant_review_system.models.role import Role
from app.restaurant_review_system.models.permission import Permission
from app.restaurant_review_system.models.role_permission_mapper import (
    RolePermissionMapping,
)
from app.restaurant_review_system.models.user_permission_mapper import (
    UserPermissionMapping,
)
from app.restaurant_review_system.models.session import get_db
from app.restaurant_review_system.config.config import settings
from sqlalchemy.orm import Session
from app.restaurant_review_system.utils.http_constants import HttpConstants
from fastapi.security import HTTPBearer


class CheckBearer(HTTPBearer):
    pass


class JWTAuth:

    @staticmethod
    def generate_payload():
        payload = {
            "iss": "tabletalks-server",
            "aud": "tabletalks-client",
            "exp": int(
                datetime.now().timestamp() + timedelta(hours=500).total_seconds()
            ),
            "iat": int(datetime.now().timestamp()),
            "nbf": int(datetime.now().timestamp()),
        }

        return payload

    @staticmethod
    def generate_token(user_cred: User, db: Session):

        payload = JWTAuth.generate_payload()
        payload["sub"] = str(user_cred.id)
        payload["role_id"] = str(user_cred.role_id)
        role = db.query(Role).filter(and_(Role.id == user_cred.role_id)).first()
        token = jwt.encode(
            payload, settings.ACCESS_SECRET_KEY, algorithm=settings.ALGORITHM
        )
        role_name = role.name
        token_dict = {"token": token, "role": role_name.lower()}
        return token_dict

    @staticmethod
    def validate_token(token: str = Depends(CheckBearer())):

        token_payload = jwt.decode(
            token.credentials,
            settings.ACCESS_SECRET_KEY,
            algorithms=settings.ALGORITHM,
            audience="tabletalks-client",
            issuer="tabletalks-server",
        )

        return token_payload

    @staticmethod
    def authorize_user(endpoint_id: str):
        def access_id(
            payload: dict = Depends(JWTAuth.validate_token),
            db: Session = Depends(get_db),
        ):
            permission_list = []
            payload_role_id = str(payload["role_id"])
            user_id = str(payload["sub"])

            db_permission = (
                db.query(Permission)
                .filter(and_(Permission.name == endpoint_id, Permission.is_active))
                .first()
            )
            if not db_permission:
                raise HTTPException(status_code=404, detail=HttpConstants.HTTP_404_PERMISSION)

            db_role_id = (
                db.query(Role)
                .filter(and_(Role.id == payload_role_id, Role.is_active))
                .first()
            )
            if not db_role_id:
                raise HTTPException(status_code=404, detail=HttpConstants.HTTP_404_ROLE)

            role_permissions = (
                db.query(RolePermissionMapping)
                .filter(
                    and_(
                        RolePermissionMapping.role_id == db_role_id.id,
                        RolePermissionMapping.is_active,
                    )
                )
                .all()
            )

            user_permissions = (
                db.query(UserPermissionMapping)
                .filter(
                    and_(
                        UserPermissionMapping.user_id == user_id,
                        UserPermissionMapping.is_granted,
                    )
                )
                .all()
            )

            role_permission_id_list = [
                role_permission.permission_id for role_permission in role_permissions
            ]

            for permission in user_permissions:
                if permission.id in role_permission_id_list:
                    if permission.is_granted:
                        permission_list.append(permission.id)
                else:
                    permission_list.append(permission.id)

            for permission_id in role_permission_id_list:
                if permission_id not in permission_list:
                    permission_list.append(permission_id)

            if db_permission.id not in permission_list:
                raise HTTPException(status_code=403, detail=HttpConstants.HTTP_403_RESPONSE)
            return payload

        return access_id
