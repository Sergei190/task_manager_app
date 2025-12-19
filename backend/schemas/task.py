from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class TaskBase(BaseModel):
    """
    Базовая схема задачи, содержащая поля,
    общие для создания и обновления задачи.
    """
    title: str = Field(..., min_length=1, max_length=255, description="Заголовок задачи")
    description: Optional[str] = Field(None, max_length=1000, description="Описание задачи (опционально)")
    is_completed: bool = Field(default=False, description="Статус выполнения задачи")


class TaskCreate(TaskBase):
    """
    Схема для создания новой задачи.
    Не содержит id или дату создания, так как они устанавливаются сервером.
    Соответствует YAGNI: нет лишних полей.
    """
    pass


class TaskUpdate(BaseModel):
    """
    Схема для частичного или полного обновления задачи.
    Поля опциональны, чтобы позволить частичное обновление (PATCH).
    """
    title: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = Field(None, max_length=1000)
    is_completed: Optional[bool] = None


class TaskResponse(TaskBase):
    """
    Схема для ответа API, включает id и дату создания.
    Наследует общие поля из TaskBase, следуя DRY.
    """
    id: int = Field(..., description="Уникальный идентификатор задачи")
    created_at: datetime = Field(..., description="Дата и время создания задачи")

    class Config:
        """
        Pydantic v2: orm_mode теперь называется from_attributes.
        Позволяет создавать схему из ORM-объекта (например, SQLAlchemy model instance).
        """
        from_attributes = True