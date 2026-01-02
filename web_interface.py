#!/usr/bin/env python3
"""
Web interface for the Todo In-Memory Console Application
"""

from flask import Flask, request, jsonify, render_template_string
import threading
import time
from src.services.task_service import TaskService
from src.models.task import TaskStatus

# Global task service instance for the web app
task_service = TaskService()

app = Flask(__name__)

# HTML template for the web interface
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>Todo In-Memory Console Application</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; background-color: #f5f5f5; }
        .container { max-width: 800px; margin: 0 auto; background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
        h1 { color: #333; text-align: center; }
        .form-group { margin: 15px 0; }
        label { display: block; margin-bottom: 5px; font-weight: bold; }
        input, textarea { width: 100%; padding: 8px; border: 1px solid #ddd; border-radius: 4px; box-sizing: border-box; }
        button { background-color: #007bff; color: white; padding: 10px 20px; border: none; border-radius: 4px; cursor: pointer; margin: 5px; }
        button:hover { background-color: #0056b3; }
        .task { border: 1px solid #eee; padding: 10px; margin: 10px 0; border-radius: 4px; background-color: #fafafa; }
        .task.completed { background-color: #e8f5e8; }
        .task.pending { background-color: #fff3cd; }
        .status { font-weight: bold; }
        .actions { margin-top: 10px; }
        .error { color: red; }
        .success { color: green; }
    </style>
</head>
<body>
    <div class="container">
        <h1>Todo In-Memory Console Application</h1>

        <div id="message"></div>

        <h2>Add Task</h2>
        <div class="form-group">
            <label for="title">Title:</label>
            <input type="text" id="title" required>
        </div>
        <div class="form-group">
            <label for="description">Description:</label>
            <textarea id="description"></textarea>
        </div>
        <button onclick="addTask()">Add Task</button>

        <h2>Tasks</h2>
        <div id="tasks"></div>

        <h2>Update Task</h2>
        <div class="form-group">
            <label for="updateId">Task ID:</label>
            <input type="number" id="updateId" min="1">
        </div>
        <div class="form-group">
            <label for="updateTitle">New Title (optional):</label>
            <input type="text" id="updateTitle">
        </div>
        <div class="form-group">
            <label for="updateDescription">New Description (optional):</label>
            <textarea id="updateDescription"></textarea>
        </div>
        <button onclick="updateTask()">Update Task</button>

        <h2>Other Actions</h2>
        <div class="form-group">
            <label for="actionId">Task ID:</label>
            <input type="number" id="actionId" min="1">
        </div>
        <button onclick="completeTask()">Complete Task</button>
        <button onclick="incompleteTask()">Mark Incomplete</button>
        <button onclick="deleteTask()">Delete Task</button>
    </div>

    <script>
        // Function to show messages
        function showMessage(text, isError = false) {
            const messageDiv = document.getElementById('message');
            messageDiv.innerHTML = '<p class="' + (isError ? 'error' : 'success') + '">' + text + '</p>';
            setTimeout(() => messageDiv.innerHTML = '', 3000);
        }

        // Function to fetch and display tasks
        function loadTasks() {
            fetch('/tasks')
                .then(response => response.json())
                .then(data => {
                    const tasksDiv = document.getElementById('tasks');
                    if (data.tasks.length === 0) {
                        tasksDiv.innerHTML = '<p>No tasks found.</p>';
                        return;
                    }

                    let html = '';
                    data.tasks.forEach(task => {
                        html += `
                            <div class="task ${task.status}">
                                <div><strong>[${task.id}] ${task.title}</strong> — <span class="status">${task.status}</span></div>
                                ${task.description ? '<div>' + task.description + '</div>' : ''}
                                <div class="actions">
                                    <button onclick="fillUpdateForm(${task.id}, '${task.title}', '${task.description || ''}')">Edit</button>
                                    <button onclick="deleteTaskById(${task.id})">Delete</button>
                                    <button onclick="toggleComplete(${task.id}, '${task.status}')">
                                        ${task.status === 'completed' ? 'Mark Incomplete' : 'Complete'}
                                    </button>
                                </div>
                            </div>
                        `;
                    });
                    tasksDiv.innerHTML = html;
                })
                .catch(error => showMessage('Error loading tasks: ' + error, true));
        }

        // Function to add a task
        function addTask() {
            const title = document.getElementById('title').value;
            const description = document.getElementById('description').value;

            if (!title) {
                showMessage('Title is required', true);
                return;
            }

            fetch('/add', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    title: title,
                    description: description
                })
            })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    showMessage('Task added successfully');
                    document.getElementById('title').value = '';
                    document.getElementById('description').value = '';
                    loadTasks();
                } else {
                    showMessage(data.error || 'Error adding task', true);
                }
            })
            .catch(error => showMessage('Error adding task: ' + error, true));
        }

        // Function to update a task
        function updateTask() {
            const id = document.getElementById('updateId').value;
            const title = document.getElementById('updateTitle').value;
            const description = document.getElementById('updateDescription').value;

            if (!id) {
                showMessage('Task ID is required', true);
                return;
            }

            fetch('/update', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    id: parseInt(id),
                    title: title || undefined,
                    description: description || undefined
                })
            })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    showMessage('Task updated successfully');
                    document.getElementById('updateId').value = '';
                    document.getElementById('updateTitle').value = '';
                    document.getElementById('updateDescription').value = '';
                    loadTasks();
                } else {
                    showMessage(data.error || 'Error updating task', true);
                }
            })
            .catch(error => showMessage('Error updating task: ' + error, true));
        }

        // Function to complete a task
        function completeTask() {
            const id = document.getElementById('actionId').value;

            if (!id) {
                showMessage('Task ID is required', true);
                return;
            }

            fetch('/complete', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    id: parseInt(id)
                })
            })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    showMessage('Task marked as completed');
                    document.getElementById('actionId').value = '';
                    loadTasks();
                } else {
                    showMessage(data.error || 'Error completing task', true);
                }
            })
            .catch(error => showMessage('Error completing task: ' + error, true));
        }

        // Function to mark a task as incomplete
        function incompleteTask() {
            const id = document.getElementById('actionId').value;

            if (!id) {
                showMessage('Task ID is required', true);
                return;
            }

            fetch('/incomplete', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    id: parseInt(id)
                })
            })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    showMessage('Task marked as pending');
                    document.getElementById('actionId').value = '';
                    loadTasks();
                } else {
                    showMessage(data.error || 'Error marking task as incomplete', true);
                }
            })
            .catch(error => showMessage('Error marking task as incomplete: ' + error, true));
        }

        // Function to delete a task
        function deleteTask() {
            const id = document.getElementById('actionId').value;

            if (!id) {
                showMessage('Task ID is required', true);
                return;
            }

            fetch('/delete', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    id: parseInt(id)
                })
            })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    showMessage('Task deleted successfully');
                    document.getElementById('actionId').value = '';
                    loadTasks();
                } else {
                    showMessage(data.error || 'Error deleting task', true);
                }
            })
            .catch(error => showMessage('Error deleting task: ' + error, true));
        }

        // Helper function to delete task by ID (from task list)
        function deleteTaskById(id) {
            if (confirm('Are you sure you want to delete this task?')) {
                fetch('/delete', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({
                        id: parseInt(id)
                    })
                })
                .then(response => response.json())
                .then(data => {
                    if (data.success) {
                        showMessage('Task deleted successfully');
                        loadTasks();
                    } else {
                        showMessage(data.error || 'Error deleting task', true);
                    }
                })
                .catch(error => showMessage('Error deleting task: ' + error, true));
            }
        }

        // Helper function to toggle complete/incomplete
        function toggleComplete(id, currentStatus) {
            if (currentStatus === 'completed') {
                fetch('/incomplete', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({
                        id: parseInt(id)
                    })
                })
                .then(response => response.json())
                .then(data => {
                    if (data.success) {
                        showMessage('Task marked as pending');
                        loadTasks();
                    } else {
                        showMessage(data.error || 'Error marking task as incomplete', true);
                    }
                });
            } else {
                fetch('/complete', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({
                        id: parseInt(id)
                    })
                })
                .then(response => response.json())
                .then(data => {
                    if (data.success) {
                        showMessage('Task marked as completed');
                        loadTasks();
                    } else {
                        showMessage(data.error || 'Error completing task', true);
                    }
                });
            }
        }

        // Helper function to fill update form
        function fillUpdateForm(id, title, description) {
            document.getElementById('updateId').value = id;
            document.getElementById('updateTitle').value = title;
            document.getElementById('updateDescription').value = description;
        }

        // Load tasks on page load
        window.onload = function() {
            loadTasks();
        };
    </script>
</body>
</html>
'''

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/tasks')
def get_tasks():
    tasks = task_service.get_all_tasks()
    tasks_data = []
    for task in tasks:
        tasks_data.append({
            'id': task.id,
            'title': task.title,
            'description': task.description,
            'status': task.status.value
        })
    return jsonify({'tasks': tasks_data})

@app.route('/add', methods=['POST'])
def add_task():
    data = request.json
    title = data.get('title')
    description = data.get('description', None)

    if not title:
        return jsonify({'success': False, 'error': 'Title is required'}), 400

    try:
        task = task_service.add_task(title, description)
        return jsonify({
            'success': True,
            'task': {
                'id': task.id,
                'title': task.title,
                'description': task.description,
                'status': task.status.value
            }
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/update', methods=['POST'])
def update_task():
    data = request.json
    task_id = data.get('id')
    title = data.get('title')
    description = data.get('description')

    if not task_id:
        return jsonify({'success': False, 'error': 'Task ID is required'}), 400

    updated_task = task_service.update_task(task_id, title, description)
    if updated_task:
        return jsonify({
            'success': True,
            'task': {
                'id': updated_task.id,
                'title': updated_task.title,
                'description': updated_task.description,
                'status': updated_task.status.value
            }
        })
    else:
        return jsonify({'success': False, 'error': 'Task not found'}), 404

@app.route('/delete', methods=['POST'])
def delete_task():
    data = request.json
    task_id = data.get('id')

    if not task_id:
        return jsonify({'success': False, 'error': 'Task ID is required'}), 400

    success = task_service.delete_task(task_id)
    if success:
        return jsonify({'success': True})
    else:
        return jsonify({'success': False, 'error': 'Task not found'}), 404

@app.route('/complete', methods=['POST'])
def complete_task():
    data = request.json
    task_id = data.get('id')

    if not task_id:
        return jsonify({'success': False, 'error': 'Task ID is required'}), 400

    completed_task = task_service.complete_task(task_id)
    if completed_task:
        return jsonify({
            'success': True,
            'task': {
                'id': completed_task.id,
                'title': completed_task.title,
                'description': completed_task.description,
                'status': completed_task.status.value
            }
        })
    else:
        return jsonify({'success': False, 'error': 'Task not found'}), 404

@app.route('/incomplete', methods=['POST'])
def incomplete_task():
    data = request.json
    task_id = data.get('id')

    if not task_id:
        return jsonify({'success': False, 'error': 'Task ID is required'}), 400

    incomplete_task = task_service.incomplete_task(task_id)
    if incomplete_task:
        return jsonify({
            'success': True,
            'task': {
                'id': incomplete_task.id,
                'title': incomplete_task.title,
                'description': incomplete_task.description,
                'status': incomplete_task.status.value
            }
        })
    else:
        return jsonify({'success': False, 'error': 'Task not found'}), 404

if __name__ == '__main__':
    print("Starting Todo Web Interface...")
    print("Visit http://localhost:5000 to see the application")
    print("Note: This is a demonstration interface. The actual application is a CLI tool.")
    app.run(debug=True, host='0.0.0.0', port=5000)