import logging

from fastapi import FastAPI

from app.api.routes import health, products
from app.core.config import settings

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title=settings.APP_NAME,
    description="Backend service for CloudMart Enterprise Platform",
    version=settings.APP_VERSION,
)

app.include_router(health.router)
app.include_router(products.router)


@app.on_event("startup")
def startup_event():
    logger.info("Starting %s in %s environment", settings.APP_NAME, settings.ENVIRONMENT)
