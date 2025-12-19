const API_BASE_URL = 'http://localhost:8000';

async function getTasks() {
    const response = await fetch(`${API_BASE_URL}/tasks`);
    if (!response.ok) throw new Error('Ошибка загрузки задач');
    return await response.json();
}

async function createTask(title, description) {
    const response = await fetch(`${API_BASE_URL}/tasks`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ title, description, is_completed: false })
    });
    if (!response.ok) throw new Error('Ошибка создания задачи');
    return await response.json();
}

async function updateTask(id, is_completed) {
    const response = await fetch(`${API_BASE_URL}/tasks/${id}`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ is_completed })
    });
    if (!response.ok) throw new Error('Ошибка обновления задачи');
    return await response.json();
}

async function deleteTask(id) {
    const response = await fetch(`${API_BASE_URL}/tasks/${id}`, {
        method: 'DELETE'
    });
    if (!response.ok) throw new Error('Ошибка удаления задачи');
    return response.status === 204;
}