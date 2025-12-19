async function loadTasks() {
    try {
        const tasks = await getTasks();
        renderTasks(tasks);
    } catch (err) {
        alert(err.message);
    }
}

async function createTask() {
    const title = document.getElementById('task-title').value.trim();
    const description = document.getElementById('task-description').value;

    if (!title) {
        alert('Заголовок обязателен!');
        return;
    }

    try {
        await createTask(title, description);
        document.getElementById('task-title').value = '';
        document.getElementById('task-description').value = '';
        loadTasks();
    } catch (err) {
        alert(err.message);
    }
}

document.addEventListener('DOMContentLoaded', loadTasks);