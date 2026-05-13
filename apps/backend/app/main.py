import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.routes import health, orders, products
from app.core.config import settings
from app.core.database import init_database

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting %s in %s environment", settings.APP_NAME, settings.ENVIRONMENT)
    init_database()
    logger.info("Database initialization completed")
    yield
    logger.info("Stopping %s", settings.APP_NAME)


app = FastAPI(
    title=settings.APP_NAME,
    description="Backend service for CloudMart Enterprise Platform",
    version=settings.APP_VERSION,
    lifespan=lifespan,
)

app.include_router(health.router)
app.include_router(products.router)
app.include_router(orders.router)
