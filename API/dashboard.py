
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from models import User
from authentication import get_current_admin, get_current_user


router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"]
)


# 1. Admin Dashboard Statistics
@router.get("/admin")
def admin_dashboard(
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin)
):
    total_users = db.query(User).count()

    total_admins = db.query(User).filter(
        User.role == "admin"
    ).count()

    total_regular_users = db.query(User).filter(
        User.role == "user"
    ).count()

    return {
        "message": "Admin dashboard data retrieved successfully",
        "admin_name": admin.full_name,
        "statistics": {
            "total_users": total_users,
            "total_admins": total_admins,
            "total_regular_users": total_regular_users
        }
    }


# 2. User Dashboard
@router.get("/user")
def user_dashboard(
    current_user: User = Depends(get_current_user)
):
    return {
        "message": "User dashboard data retrieved successfully",
        "user": {
            "id": current_user.id,
            "full_name": current_user.full_name,
            "email": current_user.email,
            "role": current_user.role,
            "created_at": current_user.created_at
        }
    }
