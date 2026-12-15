from contextlib import asynccontextmanager
import logging
from enterprise_document_intelligence_platform.core.logging import setup_logging

setup_logging()

from fastapi import FastAPI
from enterprise_document_intelligence_platform.core.exceptions import global_exception_handler
from enterprise_document_intelligence_platform.api import health
from enterprise_document_intelligence_platform.api import login
from enterprise_document_intelligence_platform.core.config import settings

logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
  logger.info("Starting application in %s environment", settings.APP_ENV)
  logger.debug("Debug mode is %s", settings.DEBUG)
  try:
    yield
  finally:
    logger.info("Shutting down application...")

app = FastAPI(
    title=settings.APP_NAME,
    debug=settings.DEBUG,
    version="1.0.0",
    lifespan=lifespan,
)

app.add_exception_handler(Exception, global_exception_handler)

@app.get("/test-error")
def test_error():
    raise ValueError("Sensitive internal error details")

@app.get("/")
def root():
  return {"message": f"Welcome to {settings.APP_NAME}!"}

app.include_router(login.router)

app.include_router(health.router)

