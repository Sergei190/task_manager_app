# backend/api/tasks.py

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from backend.database import get_db
from backend.schemas.task import TaskCreate, TaskUpdate, TaskResponse
from backend.services.task_service import TaskService
from backend.repositories.task_repository import TaskRepository

router = APIRouter(prefix="/tasks", tags=["Tasks"])


def get_task_service(db: Session = Depends(get_db)) -> TaskService:
    """
    Зависимость для получения экземпляра сервиса задач.
    Использует сессию БД и внедряет репозиторий внутрь сервиса.
    Это позволяет изолировать слои и следовать принципу DI.
    """
    repository = TaskRepository(db_session=db)
    return TaskService(repository=repository)


@router.get("/", response_model=List[TaskResponse])
def read_tasks(task_service: TaskService = Depends(get_task_service)):
    """
    Получить список всех задач.
    """
    tasks = task_service.get_all_tasks()
    return tasks


@router.post("/", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(task: TaskCreate, task_service: TaskService = Depends(get_task_service)):
    """
    Создать новую задачу.
    """
    new_task = task_service.create_task(
        title=task.title,
        description=task.description,
        is_completed=task.is_completed
    )
    return new_task


@router.put("/{task_id}", response_model=TaskResponse)
def update_task(
    task_id: int,
    task_update: TaskUpdate,
    task_service: TaskService = Depends(get_task_service)
):
    """
    Обновить существующую задачу по ID.
    """
    updated_task = task_service.update_task(
        task_id=task_id,
        title=task_update.title,
        description=task_update.description,
        is_completed=task_update.is_completed
    )
    if not updated_task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    return updated_task


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int, task_service: TaskService = Depends(get_task_service)):
    """
    Удалить задачу по ID.
    """
    deleted = task_service.delete_task(task_id=task_id)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    return