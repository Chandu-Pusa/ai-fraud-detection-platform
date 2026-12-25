from app.db.base import Base
from app.db.database import engine

# Import models so SQLAlchemy registers them
from app.models.user import User


def init_db():
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully!")


if __name__ == "__main__":
    init_db()