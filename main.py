from fastapi import FastAPI

from app.api.health import router as health_router
from app.core.config import settings
from app.api.user import router as user_router

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.VERSION
)

app.include_router(health_router)
app.include_router(user_router)



@app.get("/")
def root():
    return {
        "message": settings.APP_NAME,
        "version": settings.VERSION
    }