from enterprise_document_intelligence_platform.core.config import settings


print(settings.APP_ENV)
print("Database configured:", bool(settings.DATABASE_URL))