import os
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict
from dotenv import load_dotenv

# .env в корне проекта (не зависит от cwd при запуске)
PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")


class Settings(BaseSettings):
    # API
    API_URL: str = "http://localhost:8000"
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000
    SECRET_KEY: str = "your-secret-key"
    ENVIRONMENT: str = "development"
    DEBUG: bool = True

    # Database: PostgreSQL или SQLite (USE_SQLITE=true — без Docker/Postgres)
    USE_SQLITE: bool = False
    DATABASE_URL: str = ""
    DB_USER: str = "techshop_user"
    DB_PASSWORD: str = "secure_password"
    DB_HOST: str = "localhost"
    DB_PORT: int = 5432
    DB_NAME: str = "techshop_db"

    @staticmethod
    def _normalize_db_url(url: str) -> str:
        # Render отдаёт postgres:// — SQLAlchemy 2 нужен postgresql://
        if url.startswith("postgres://"):
            return url.replace("postgres://", "postgresql://", 1)
        return url

    @property
    def database_url(self) -> str:
        if self.DATABASE_URL:
            return self._normalize_db_url(self.DATABASE_URL)
        if self.USE_SQLITE:
            return f"sqlite:///{PROJECT_ROOT / 'techshop.db'}"
        return (
            f"postgresql://{self.DB_USER}:{self.DB_PASSWORD}"
            f"@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
        )

    # Bot
    BOT_TOKEN: str = ""
    ADMIN_CHAT_ID: str = ""

    # Mini App (GitHub Pages: https://<user>.github.io/<repo>/)
    MINI_APP_URL: str = "http://localhost:3000"
    # CORS: origins через запятую; пусто = ["*"]
    CORS_ORIGINS: str = ""

    model_config = SettingsConfigDict(
        env_file=str(PROJECT_ROOT / ".env"),
        extra="ignore",
    )


settings = Settings()
