from functools import lru_cache
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_env: str = "local"
    app_name: str = "ledgerbridge-api"
    app_version: str = "0.1.0"
    app_debug: bool = True
    log_level: str = "INFO"
    api_cors_origins: str = "http://localhost:3000"
    database_url: str = (
        "postgresql+psycopg://postgres:postgres@127.0.0.1:55432/ledgerbridge"
    )
    redis_url: str = "redis://localhost:6379/0"
    object_storage_endpoint: str = "http://localhost:9000"
    object_storage_region: str = "ap-southeast-1"
    object_storage_bucket: str = "ledgerbridge-local"
    object_storage_access_key: str = "minio"
    object_storage_secret_key: str = "minio123"
    auth_jwt_verification_mode: Literal["local_hs256", "jwks"] = "local_hs256"
    auth_jwks_url: str = ""
    auth_jwt_secret: str = "ledgerbridge-local-dev-secret"
    auth_audience: str = "ledgerbridge-api"
    auth_issuer: str = ""
    sentry_dsn: str = ""

    @property
    def cors_origins(self) -> list[str]:
        origins = [
            origin.strip()
            for origin in self.api_cors_origins.split(",")
            if origin.strip()
        ]
        return origins or ["http://localhost:3000"]


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
