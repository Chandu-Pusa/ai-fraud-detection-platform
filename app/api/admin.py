from fastapi import APIRouter, Depends

from app.core.auth import require_roles
from app.core.roles import UserRole
from app.models.user import User


router = APIRouter(
    prefix="/admin",
    tags=["Admin"]
)


@router.get("/dashboard")
def admin_dashboard(
    current_user: User = Depends(
        require_roles(UserRole.ADMIN)
    )
):
    return {
        "message": "Welcome to Admin Dashboard",
        "username": current_user.username,
        "role": current_user.role
    }