from app.restaurant_review_system.models.user import User
from app.restaurant_review_system.models.role import Role
from sqlalchemy.orm import Session
import uuid
from app.restaurant_review_system.utils.pass_hashing import HashUtil


def seed_superadmin(db: Session):
    super_admin_role_id = db.query(Role).filter(Role.name == "SUPER_ADMIN").first()
    super_admin_id = str(uuid.uuid4())
    super_admin_password = "12345678"
    super_admin_dict = {
        "id": super_admin_id,
        "name": "Soham Kolapkar",
        "created_by": super_admin_id,
        "email": "soham@gmail.com",
        "password": HashUtil.hash_password(super_admin_password),
        "is_active": True,
        "role_id": super_admin_role_id.id,
        "mobile_no": "9307296260",
    }

    existing_admin = (
        db.query(User).filter(User.email == super_admin_dict.get("email")).first()
    )

    if not existing_admin:
        new_admin = User(
            id=super_admin_dict["id"],
            name=super_admin_dict["name"],
            created_by=super_admin_dict["created_by"],
            email=super_admin_dict["email"],
            password=super_admin_dict["password"],
            is_active=super_admin_dict["is_active"],
            role_id=super_admin_dict["role_id"],
            mobile_no=super_admin_dict["mobile_no"],
        )

        db.add(new_admin)
        db.commit()
        print("New Admin Created")
    else:
        print("Admin already Exists")
