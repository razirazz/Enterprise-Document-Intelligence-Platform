from fastapi import APIRouter
from enterprise_document_intelligence_platform.core.config import settings


router = APIRouter(
    prefix="/api/v1",
    tags=["Health"]
)

@router.get("/health")
async def health_check():
  return {
      "status": "healthy",
      "environment": settings.APP_ENV,
  }

  