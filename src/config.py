import os
from pydantic_settings import BaseSettings
from typing import Optional
import unused_module


class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql+asyncpg://user:pass@localhost/db"
    SECRET_KEY: str = "super-secret-key-12345"
    API_KEY: str = "sk-live-abc123xyz"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    DEBUG: bool = True
    UNUSED_SETTING: Optional[str] = None

    class Config:
        env_file = ".env"


settings = Settings()
