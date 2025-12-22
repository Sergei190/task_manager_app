async function loadTasks() {
    try {
        const tasks = await getTasks();
        renderTasks(tasks);
    } catch (err) {
        alert(err.message);
    }
}

async function handleCreateTask() {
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

function renderTasks(tasks) {
    const tasksList = document.getElementById('tasks-list');
    tasksList.innerHTML = ''; // Очищаем список перед рендерингом

    if (tasks.length === 0) {
        tasksList.innerHTML = '<li>Список задач пуст.</li>';
        return;
    }

    tasks.forEach(task => {
        const li = document.createElement('li');
        li.id = `task-${task.id}`;

        if (task.is_completed) {
            li.classList.add('completed');
        }

        const taskContent = document.createElement('span');
        taskContent.textContent = `${task.title} - ${task.description || 'Без описания'}`;

        const dateSpan = document.createElement('small');
        dateSpan.textContent = `Создано: ${new Date(task.created_at).toLocaleString()}`;
        dateSpan.style.marginLeft = '10px';
        dateSpan.style.color = '#7f8c8d';

        const completeBtn = document.createElement('button');
        completeBtn.textContent = task.is_completed ? 'Вернуть' : 'Завершить';
        completeBtn.addEventListener('click', () => toggleComplete(task.id, !task.is_completed));

        const deleteBtn = document.createElement('button');
        deleteBtn.textContent = 'Удалить';
        deleteBtn.addEventListener('click', () => deleteTaskById(task.id));

        li.appendChild(taskContent);
        li.appendChild(dateSpan);
        li.appendChild(completeBtn);
        li.appendChild(deleteBtn);

        tasksList.appendChild(li);
    });
}

async function toggleComplete(taskId, isCompleted) {
    try {
        const updatedTask = await updateTask(taskId, isCompleted);
        loadTasks();
    } catch (err) {
        alert(err.message);
    }
}

async function deleteTaskById(taskId) {
    if (confirm('Вы уверены, что хотите удалить эту задачу?')) {
        try {
            await deleteTask(taskId);
            loadTasks();
        } catch (err) {
            alert(err.message);
        }
    }
}