# Todo In-Memory Console Application

A command-line Todo app that maintains tasks only in memory and supports full task lifecycle operations.

## Features

- Add tasks with title and description
- View all tasks with their status
- Update task details
- Delete tasks
- Mark tasks as complete/incomplete

## Prerequisites

- Python 3.13+
- UV package manager

## Setup

1. Install dependencies using UV:
   ```bash
   uv sync
   ```

## Usage

```bash
# Add a new task
python src/cli/main.py add --title "Task Title" --description "Task Description"

# List all tasks
python src/cli/main.py list

# Update task details
python src/cli/main.py update --id 1 --title "New Title" --description "New Description"

# Delete a task
python src/cli/main.py delete --id 1

# Mark task as complete
python src/cli/main.py complete --id 1

# Mark task as incomplete
python src/cli/main.py incomplete --id 1

# Show help
python src/cli/main.py --help
```

## Command Documentation

### Add Task
```bash
python src/cli/main.py add --title "Task Title" --description "Task Description"
```
- `--title`: Required task title
- `--description`: Optional task description

### List Tasks
```bash
python src/cli/main.py list
```
- Shows all tasks with ID, title, status, and description

### Update Task
```bash
python src/cli/main.py update --id 1 --title "New Title" --description "New Description"
```
- `--id`: Required task ID
- `--title`: Optional new title
- `--description`: Optional new description

### Delete Task
```bash
python src/cli/main.py delete --id 1
```
- `--id`: Required task ID

### Mark Complete
```bash
python src/cli/main.py complete --id 1
```
- `--id`: Required task ID

### Mark Incomplete
```bash
python src/cli/main.py incomplete --id 1
```
- `--id`: Required task ID

## Architecture

- **Models**: Data structures (src/models/)
- **Services**: Business logic (src/services/)
- **CLI**: Command-line interface (src/cli/)
- **Lib**: Utilities (src/lib/)

## Testing

Run all tests with pytest:
```bash
pytest
```

Run specific test files:
```bash
pytest tests/unit/
pytest tests/integration/
```

## Project Structure

```
project/
├── src/
│   ├── models/
│   │   └── task.py          # Task data model with ID, title, description, status
│   ├── services/
│   │   └── task_service.py  # Business logic for task operations
│   ├── cli/
│   │   └── main.py          # CLI entry point and command processing
│   └── lib/
│       └── validators.py    # Input validation utilities
├── tests/
│   ├── unit/
│   │   └── test_task_service.py     # Task model and service tests
│   ├── integration/
│   │   └── test_cli.py     # CLI integration tests
│   └── contract/
│       └── test_api_contract.py  # API contract tests
└── pyproject.toml          # Project dependencies and configuration
```

## Development

This project follows the Spec-Driven Development methodology with the following workflow:
1. Specification: Define requirements in `specs/001-todo-app-cli/spec.md`
2. Planning: Design implementation in `specs/001-todo-app-cli/plan.md`
3. Tasks: Break down work in `specs/001-todo-app-cli/tasks.md`
4. Implementation: Code the solution following the task list