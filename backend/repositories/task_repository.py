from typing import List, Optional
from sqlalchemy.orm import Session
from backend.models.task import Task as TaskModel

class TaskRepository:
    """
    Репозиторий для работы с сущностью Task в базе данных.
    Абстрагирует логику доступа к данным, позволяя изолировать
    бизнес-логику (сервисный слой) от деталей взаимодействия с БД.
    Следует принципам DIP, SRP, DRY и Law of Demeter.
    """

    def __init__(self, db_session: Session):
        """
        Инициализирует репозиторий с сессией базы данных.
        Позволяет внедрять зависимость (DI), что упрощает тестирование.
        """
        self.db = db_session

    def get_all_tasks(self) -> List[TaskModel]:
        """
        Возвращает список всех задач из базы данных.
        """
        return self.db.query(TaskModel).all()

    def get_task_by_id(self, task_id: int) -> Optional[TaskModel]:
        """
        Возвращает задачу по её уникальному идентификатору.
        Возвращает None, если задача не найдена.
        """
        return self.db.query(TaskModel).filter(TaskModel.id == task_id).first()

    def create_task(self, title: str, description: Optional[str], is_completed: bool) -> TaskModel:
        """
        Создает новую задачу в базе данных и возвращает её ORM-объект.
        """
        new_task = TaskModel(
            title=title,
            description=description,
            is_completed=is_completed
        )
        self.db.add(new_task)
        self.db.commit()
        self.db.refresh(new_task)
        return new_task

    def update_task(self, task_id: int, title: Optional[str], description: Optional[str], is_completed: Optional[bool]) -> Optional[TaskModel]:
        """
        Обновляет существующую задачу по ID.
        Возвращает обновленный ORM-объект или None, если задача не найдена.
        """
        task = self.get_task_by_id(task_id)
        if task:
            if title is not None:
                task.title = title
            if description is not None:
                task.description = description
            if is_completed is not None:
                task.is_completed = is_completed

            self.db.commit()
            self.db.refresh(task)
        return task

    def delete_task(self, task_id: int) -> bool:
        """
        Удаляет задачу по ID.
        Возвращает True, если задача была удалена, иначе False.
        """
        task = self.get_task_by_id(task_id)
        if task:
            self.db.delete(task)
            self.db.commit()
            return True
        return False