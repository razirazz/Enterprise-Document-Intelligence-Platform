from fastapi import FastAPI
from enterprise_document_intelligence_platform.core.config import settings
from enterprise_document_intelligence_platform.api import health
from contextlib import asynccontextmanager
import logging


logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting application in %s environment", settings.APP_ENV)
    try:
        yield
    finally:
        logger.info("Shutting down application...")

app = FastAPI(
    title=settings.APP_NAME, 
    debug=settings.DEBUG,
    version="1.0.0",
    lifespan=lifespan
)

@app.get("/")
def root():
    return {"message": f"Welcome to {settings.APP_NAME}!"}

app.include_router(health.router)
