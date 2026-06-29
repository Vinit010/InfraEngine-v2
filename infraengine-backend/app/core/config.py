"""
Central configuration, loaded from environment variables (via .env in dev).

Swapping from SQLite to Postgres later is just changing DATABASE_URL —
nothing else in the codebase needs to change, since SQLAlchemy abstracts
the dialect differences.
"""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_url: str = "sqlite:///./infraengine.db"
    secret_key: str = "change-this-to-a-long-random-string-before-deploying"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 60
    allowed_origins: str = "http://localhost:8000,http://127.0.0.1:8000"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    @property
    def cors_origins(self) -> list[str]:
        return [origin.strip() for origin in self.allowed_origins.split(",") if origin.strip()]


settings = Settings()
