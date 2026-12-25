from fastapi import APIRouter

from app.db.database import test_connection

router = APIRouter()


@router.get("/health")
def health_check():
    return {
        "status": "healthy",
        "database": test_connection()
    }