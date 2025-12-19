from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./tasks.db")

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False} if DATABASE_URL.startswith("sqlite:") else {},
    echo=False
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    """
    Генератор сессии базы данных для использования в зависимостях FastAPI.
    Открывает сессию в начале запроса и закрывает (а точнее, возвращает в пул) в конце.
    Это гарантирует, что каждая операция работает в рамках одной транзакции и не мешает другим.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()