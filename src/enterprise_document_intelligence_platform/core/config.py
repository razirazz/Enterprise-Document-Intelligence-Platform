from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Literal

class Settings(BaseSettings):
    APP_NAME: str
    APP_ENV: Literal["development", "testing", "production"] = "development"
    DEBUG: bool = False

    DATABASE_URL: str
    REDIS_URL: str
    CHROMA_PERSIST_DIRECTORY: str = "./storage/chroma"

    model_config = SettingsConfigDict(
        env_file=".env", 
        env_file_encoding="utf-8",
        case_sensitive=True
    )


settings = Settings()