document.addEventListener('DOMContentLoaded', () => {
    const newTodoInput = document.getElementById('new-todo-input');
    const addTodoButton = document.getElementById('add-todo-button');
    const todoList = document.getElementById('todo-list');

    // Load todos from local storage
    let todos = JSON.parse(localStorage.getItem('todos')) || [];

    function saveTodos() {
        localStorage.setItem('todos', JSON.stringify(todos));
    }

    function renderTodos() {
        todoList.innerHTML = ''; // Clear current list
        todos.forEach((todo, index) => {
            const listItem = document.createElement('li');
            listItem.classList.toggle('completed', todo.completed);
            listItem.dataset.index = index;

            const todoTextSpan = document.createElement('span');
            todoTextSpan.textContent = todo.text;
            todoTextSpan.addEventListener('click', () => toggleTodoCompletion(index));

            const deleteButton = document.createElement('button');
            deleteButton.textContent = 'Delete';
            deleteButton.addEventListener('click', () => deleteTodo(index));

            listItem.appendChild(todoTextSpan);
            listItem.appendChild(deleteButton);
            todoList.appendChild(listItem);
        });
    }

    function addTodo() {
        const todoText = newTodoInput.value.trim();
        if (todoText !== '') {
            todos.push({ text: todoText, completed: false });
            newTodoInput.value = '';
            saveTodos();
            renderTodos();
        }
    }

    function deleteTodo(index) {
        todos.splice(index, 1);
        saveTodos();
        renderTodos();
    }

    function toggleTodoCompletion(index) {
        todos[index].completed = !todos[index].completed;
        saveTodos();
        renderTodos();
    }

    addTodoButton.addEventListener('click', addTodo);

    newTodoInput.addEventListener('keypress', (event) => {
        if (event.key === 'Enter') {
            addTodo();
        }
    });

    // Initial render of todos
    renderTodos();
});