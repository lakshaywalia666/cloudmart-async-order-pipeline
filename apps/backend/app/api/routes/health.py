from fastapi import APIRouter

from app.core.cache import check_redis_connection
from app.core.config import settings
from app.core.database import check_database_connection

router = APIRouter()


@router.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": "cloudmart-backend",
        "version": settings.APP_VERSION,
        "environment": settings.ENVIRONMENT,
        "database": check_database_connection(),
        "redis": check_redis_connection(),
    }
