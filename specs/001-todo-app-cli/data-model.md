# Data Model: Todo In-Memory Console Application

**Feature**: Todo In-Memory Console Application
**Date**: 2026-01-02
**Branch**: 001-todo-app-cli

## Entity: Task

### Fields
- **id**: integer, unique, required
  - Auto-incrementing identifier starting from 1
  - Used for referencing tasks in operations
- **title**: string, required
  - Task title provided by user
  - Minimum length: 1 character
- **description**: string, optional
  - Task description provided by user
  - Can be empty or null
- **status**: enum (pending | completed), required
  - Current state of the task
  - Default value: "pending"

### Validation Rules
- Title must not be empty or null
- ID must be unique within the application session
- Status must be one of the allowed enum values
- ID must be a positive integer

### State Transitions
- **Pending** → **Completed**: When user marks task as complete
- **Completed** → **Pending**: When user marks task as incomplete

### Relationships
- No relationships with other entities (standalone entity)

## Entity: Command

### Fields
- **action**: string, required
  - Command type (add, list, update, delete, complete, incomplete)
- **parameters**: dictionary, optional
  - Command-specific parameters (e.g., title, description, task_id)
- **timestamp**: datetime, required
  - When the command was executed

### Validation Rules
- Action must be one of the supported command types
- Required parameters must be present for each action type
- Task ID must be valid when required by the command

### Relationships
- Commands operate on Task entities