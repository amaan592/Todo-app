# API Contracts: Todo In-Memory Console Application

**Feature**: Todo In-Memory Console Application
**Date**: 2026-01-02
**Branch**: 001-todo-app-cli

## Command Interface Contracts

### Add Task Command
```
Command: add
Parameters:
  - title (string, required): Task title
  - description (string, optional): Task description

Success Response:
  - Status: 0
  - Message: "Task added successfully with ID: {id}"
  - Data: {id, title, description, status: "pending"}

Error Response:
  - Status: 1
  - Message: "Error message describing the issue"
```

### List Tasks Command
```
Command: list
Parameters: None

Success Response:
  - Status: 0
  - Message: "Tasks retrieved successfully"
  - Data: Array of task objects [{id, title, description, status}]

Error Response:
  - Status: 1
  - Message: "Error message describing the issue"
```

### Update Task Command
```
Command: update
Parameters:
  - id (integer, required): Task identifier
  - title (string, optional): New task title
  - description (string, optional): New task description

Success Response:
  - Status: 0
  - Message: "Task updated successfully"
  - Data: {id, title, description, status}

Error Response:
  - Status: 1
  - Message: "Error message describing the issue"
```

### Delete Task Command
```
Command: delete
Parameters:
  - id (integer, required): Task identifier

Success Response:
  - Status: 0
  - Message: "Task deleted successfully"
  - Data: {id}

Error Response:
  - Status: 1
  - Message: "Error message describing the issue"
```

### Complete Task Command
```
Command: complete
Parameters:
  - id (integer, required): Task identifier

Success Response:
  - Status: 0
  - Message: "Task marked as completed"
  - Data: {id, status: "completed"}

Error Response:
  - Status: 1
  - Message: "Error message describing the issue"
```

### Incomplete Task Command
```
Command: incomplete
Parameters:
  - id (integer, required): Task identifier

Success Response:
  - Status: 0
  - Message: "Task marked as pending"
  - Data: {id, status: "pending"}

Error Response:
  - Status: 1
  - Message: "Error message describing the issue"
```