def test_create_task(client):
    response = client.post("/tasks/", json={
        "title": "Test Task",
        "description": "A test task",
        "is_completed": False
    })
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Task"
    assert data["description"] == "A test task"
    assert data["is_completed"] is False
    assert "id" in data
    assert "created_at" in data


def test_read_tasks(client):
    # Создаём задачу
    client.post("/tasks/", json={
        "title": "First Task",
        "description": "A test task",
        "is_completed": False
    })
    client.post("/tasks/", json={
        "title": "Second Task",
        "description": "Another test task",
        "is_completed": True
    })

    response = client.get("/tasks/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["title"] == "First Task"
    assert data[1]["title"] == "Second Task"


def test_update_task(client):
    # Создаём задачу
    create_response = client.post("/tasks/", json={
        "title": "Task to Update",
        "description": "Original description",
        "is_completed": False
    })
    task_id = create_response.json()["id"]

    response = client.put(f"/tasks/{task_id}", json={
        "title": "Updated Task",
        "description": "New description",
        "is_completed": True
    })
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Task"
    assert data["description"] == "New description"
    assert data["is_completed"] is True


def test_update_task_not_found(client):
    response = client.put("/tasks/999", json={
        "title": "Updated Task",
        "description": "New description",
        "is_completed": True
    })
    assert response.status_code == 404


def test_delete_task(client):
    # Создаём задачу
    create_response = client.post("/tasks/", json={
        "title": "Task to Delete",
        "description": "To be deleted",
        "is_completed": False
    })
    task_id = create_response.json()["id"]

    response = client.delete(f"/tasks/{task_id}")
    assert response.status_code == 204

    # Проверяем, что задача удалена
    get_response = client.get(f"/tasks/")
    assert len(get_response.json()) == 0


def test_delete_task_not_found(client):
    response = client.delete("/tasks/999")
    assert response.status_code == 404