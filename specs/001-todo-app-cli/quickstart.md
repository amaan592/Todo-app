# Quickstart Guide: Todo In-Memory Console Application

**Feature**: Todo In-Memory Console Application
**Date**: 2026-01-02
**Branch**: 001-todo-app-cli

## Prerequisites

- Python 3.13+ installed
- UV package manager installed
- Terminal/command prompt access

## Setup

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <project-directory>
   ```

2. Install dependencies using UV:
   ```bash
   uv sync
   ```

3. Run the application:
   ```bash
   python src/cli/main.py
   ```

## Available Commands

### Add Task
```bash
python src/cli/main.py add --title "Task Title" --description "Task Description"
```
- Title is required
- Description is optional
- Task is created with 'pending' status by default

### List Tasks
```bash
python src/cli/main.py list
```
- Shows all tasks with ID, title, description, and status

### Update Task
```bash
python src/cli/main.py update --id 1 --title "New Title" --description "New Description"
```
- ID is required
- Title and description are optional (only provided fields will be updated)

### Delete Task
```bash
python src/cli/main.py delete --id 1
```
- ID is required
- Confirms deletion before proceeding

### Mark Complete
```bash
python src/cli/main.py complete --id 1
```
- ID is required
- Changes task status to 'completed'

### Mark Incomplete
```bash
python src/cli/main.py incomplete --id 1
```
- ID is required
- Changes task status to 'pending'

## Example Usage

```bash
# Add a new task
python src/cli/main.py add --title "Buy groceries" --description "Milk, bread, eggs"

# List all tasks
python src/cli/main.py list

# Mark task as complete
python src/cli/main.py complete --id 1

# Update task details
python src/cli/main.py update --id 1 --title "Buy groceries and fruits"

# Delete a task
python src/cli/main.py delete --id 1
```

## Error Handling

- Invalid command parameters will display helpful error messages
- Non-existent task IDs will result in clear error notifications
- Missing required arguments will prompt with usage instructions