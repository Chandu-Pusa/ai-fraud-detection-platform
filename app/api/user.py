from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.dependencies import get_db
from app.repositories.user_repository import UserRepository
from app.services.user_service import UserService
from app.schemas.user import UserResponse

router = APIRouter()


@router.get("/users/{email}", response_model=UserResponse)
def get_user(email: str, db: Session = Depends(get_db)):

    repository = UserRepository(db)
    service = UserService(repository)

    user = service.get_user_by_email(email)

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return UserResponse(
        username=user.username,
        email=user.email
    )