from app.models.user import User
from app.schemas.user import UserCreate
from app.repositories.user_repository import UserRepository
from app.core.security import hash_password, verify_password


class UserService:

    def __init__(self, repository: UserRepository):
        self.repository = repository

    def get_user_by_email(self, email: str) -> User | None:
        return self.repository.get_by_email(email)

    def register_user(self, user_data: UserCreate) -> User:

        # Check if email already exists
        existing_user = self.repository.get_by_email(
            user_data.email
        )

        if existing_user:
            raise ValueError("Email already registered")

        # Hash password before storing
        hashed_password = hash_password(user_data.password)

        # Create user object
        new_user = User(
            username=user_data.username,
            email=user_data.email,
            password_hash=hashed_password,
            role="VIEWER"
        )

        # Save using repository
        return self.repository.create(new_user)
    
    def authenticate_user(
        self,
        email: str,
        password: str
    ) -> User | None:

        user = self.repository.get_by_email(email)

        if user is None:
            return None

        if not verify_password(password, user.password_hash):
            return None

        return user