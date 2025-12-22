import pytest
from unittest.mock import Mock
from backend.services.task_service import TaskService
from backend.models.task import Task


@pytest.fixture
def mock_repository():
    return Mock()


@pytest.fixture
def task_service(mock_repository):
    return TaskService(repository=mock_repository)


def test_create_task_success(task_service, mock_repository):
    title = "Test Task"
    description = "A new task"
    is_completed = False

    mock_task = Task(id=1, title=title, description=description, is_completed=is_completed)
    mock_repository.create_task.return_value = mock_task

    result = task_service.create_task(title, description, is_completed)

    assert result == mock_task
    mock_repository.create_task.assert_called_once_with(
        title=title,
        description=description,
        is_completed=is_completed
    )


def test_create_task_empty_title_raises_error(task_service):
    with pytest.raises(ValueError, match="Title cannot be empty or whitespace only."):
        task_service.create_task("", "Description", False)

    with pytest.raises(ValueError, match="Title cannot be empty or whitespace only."):
        task_service.create_task("   ", "Description", False)


def test_update_task_success(task_service, mock_repository):
    task_id = 1
    title = "Updated Title"
    description = "Updated Description"
    is_completed = True

    mock_task = Task(id=task_id, title=title, description=description, is_completed=is_completed)
    mock_repository.update_task.return_value = mock_task

    result = task_service.update_task(task_id, title, description, is_completed)

    assert result == mock_task
    mock_repository.update_task.assert_called_once_with(
        task_id=task_id,
        title=title,
        description=description,
        is_completed=is_completed
    )


def test_update_task_not_found_returns_none(task_service, mock_repository):
    mock_repository.update_task.return_value = None

    result = task_service.update_task(999, "New Title", "Desc", True)

    assert result is None


def test_delete_task_success(task_service, mock_repository):
    mock_repository.delete_task.return_value = True

    result = task_service.delete_task(1)

    assert result is True
    mock_repository.delete_task.assert_called_once_with(1)


def test_delete_task_not_found_returns_false(task_service, mock_repository):
    mock_repository.delete_task.return_value = False

    result = task_service.delete_task(999)

    assert result is False