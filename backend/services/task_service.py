from typing import List, Optional
from backend.models.task import Task as TaskModel
from backend.repositories.task_repository import TaskRepository


class TaskService:
    """
    Сервисный слой для бизнес-логики, связанной с задачами.
    Определяет, *что* нужно сделать, а не *как* (это делает репозиторий).
    Следует принципам SRP, DIP (через репозиторий), DI (через конструктор).
    """

    def __init__(self, repository: TaskRepository):
        """
        Инициализирует сервис с репозиторием.
        Это позволяет легко подменить реализацию репозитория (например, для тестов).
        """
        self.repository = repository

    def get_all_tasks(self) -> List[TaskModel]:
        """
        Возвращает список всех задач.
        Здесь можно добавить логику фильтрации, сортировки и т.д., если потребуется.
        """
        return self.repository.get_all_tasks()

    def get_task_by_id(self, task_id: int) -> Optional[TaskModel]:
        """
        Возвращает задачу по её ID.
        """
        return self.repository.get_task_by_id(task_id)

    def create_task(self, title: str, description: Optional[str], is_completed: bool) -> TaskModel:
        """
        Создает новую задачу.
        Здесь можно добавить валидации, ограничения, логику по умолчанию и т.д.
        """
        if len(title.strip()) == 0:
            raise ValueError("Title cannot be empty or whitespace only.")

        return self.repository.create_task(
            title=title,
            description=description,
            is_completed=is_completed
        )

    def update_task(self, task_id: int, title: Optional[str], description: Optional[str], is_completed: Optional[bool]) -> Optional[TaskModel]:
        """
        Обновляет существующую задачу.
        Возвращает обновленную задачу или None, если задача не найдена.
        """
        # Можно добавить бизнес-проверки, например, нельзя ли изменить уже завершенную задачу.
        # Пока такой логики нет, просто делегируем репозиторию.
        return self.repository.update_task(
            task_id=task_id,
            title=title,
            description=description,
            is_completed=is_completed
        )

    def delete_task(self, task_id: int) -> bool:
        """
        Удаляет задачу по ID.
        Возвращает True, если задача была удалена, иначе False.
        """
        # Можно добавить бизнес-логику, например, нельзя удалять задачи определенного типа.
        # Пока такой логики нет, просто делегируем репозиторию.
        return self.repository.delete_task(task_id)