from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.dependencies import get_db
from app.repositories.user_repository import UserRepository
from app.services.user_service import UserService
from app.schemas.user import UserResponse

from sqlalchemy.exc import IntegrityError

from app.schemas.user import UserCreate

from app.schemas.user import UserLogin, TokenResponse
from app.core.security import create_access_token

from app.core.auth import get_current_user
from app.models.user import User

router = APIRouter()


@router.post(
    "/users/register",
    response_model=UserResponse,
    status_code=201
)
def register_user(
    user_data: UserCreate,
    db: Session = Depends(get_db)
):
    repository = UserRepository(db)
    service = UserService(repository)

    try:
        user = service.register_user(user_data)
        db.commit()

        return UserResponse(
            username=user.username,
            email=user.email
        )

    except ValueError as error:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail=str(error)
        )

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Username or email already exists"
        )

@router.post("/users/login", response_model=TokenResponse)
def login_user(
    credentials: UserLogin,
    db: Session = Depends(get_db)
):
    repository = UserRepository(db)
    service = UserService(repository)

    user = service.authenticate_user(
        credentials.email,
        credentials.password
    )

    if user is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"}
        )

    access_token = create_access_token(user.id)

    return TokenResponse(
        access_token=access_token,
        token_type="bearer"
    )

@router.get("/users/me", response_model=UserResponse)
def get_my_profile(
    current_user: User = Depends(get_current_user)
):
    return UserResponse(
        username=current_user.username,
        email=current_user.email
    )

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