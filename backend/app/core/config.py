from functools import lru_cache
from typing import List

from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    APP_NAME: str = "GCC Dashboard"
    APP_VERSION: str = "0.1.0"
    API_PREFIX: str = "/api"
    ENVIRONMENT: str = "development"

    PRINCIPAL_URL: str = ""
    SLA3_URL: str = ""
    SLA4_URL: str = ""
    SLA3_GROUPS_URL: str = ""
    OK_URL: str = ""
    AUDITKEYS_URL: str = ""
    DESPROMOVIDOS_URL: str = ""
    BACKLOG_URL: str = ""
    BACKLOG_INC_URL: str = ""
    BACKLOG_RITM_URL: str = ""
    USERS_URL: str = ""
    CALLS_URL: str = ""

    REDIS_HOST: str = "redis"
    REDIS_PORT: int = 6379
    REDIS_DB: int = 0
    CACHE_TTL_SECONDS: int = 900

    REFRESH_MINUTES: int = 15
    DATA_PATH: str = "app/storage/parquet"
    RAW_DATA_PATH: str = "app/storage/raw"
    LOAD_LOG_PATH: str = "app/storage/logs/load_history.jsonl"
    CORS_ORIGINS: List[str] = ["*"]

    model_config = SettingsConfigDict(
        env_file=(".env", "../.env"),
        env_file_encoding="utf-8",
        extra="ignore",
    )

@lru_cache
def get_settings() -> Settings:
    return Settings()

settings = get_settings()
