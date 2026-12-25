from app.db.database import SessionLocal
from app.models.user import User
from app.repositories.user_repository import UserRepository


def test_create_user():
    with SessionLocal() as db:
        repository = UserRepository(db)

        user = User(
            username="testuser",
            email="test@example.com",
            password_hash="TEST_ONLY_NOT_A_REAL_HASH",
            role="VIEWER"
        )

        try:
            repository.create(user)
            db.commit()

            print("User created successfully!")
            print(f"User ID: {user.id}")

        except Exception:
            db.rollback()
            raise


if __name__ == "__main__":
    test_create_user()
