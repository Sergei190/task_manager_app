import os
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """
    Класс для хранения настроек приложения.
    Pydantic автоматически загружает значения из переменных окружения.
    Это улучшает безопасность (ключи не в коде) и гибкость (разные настройки для dev/prod).
    """
    database_url: str = os.getenv("DATABASE_URL", "sqlite:///./tasks.db")

    app_name: str = "Task Manager API"
    debug: bool = os.getenv("DEBUG", "False").lower() == "true"
    version: str = "0.1.0"

    log_level: str = os.getenv("LOG_LEVEL", "INFO")
    log_file: Optional[str] = os.getenv("LOG_FILE")

    class Config:
        extra = 'ignore'
        env_file = ".env"
        case_sensitive = True


settings = Settings()