import logging
from enterprise_document_intelligence_platform.core.config import settings
from enterprise_document_intelligence_platform.services.exception_demo import safe_division

def setup_logging() -> None:
  logging.basicConfig(
      level=logging.DEBUG if settings.DEBUG else logging.INFO,
      format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
      force=True,
  )

