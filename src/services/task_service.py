"""
Task service implementing in-memory storage and CRUD operations for tasks.
"""

from typing import List, Optional, Dict
from src.models.task import Task, TaskStatus


class TaskService:
    """Service class for managing tasks with in-memory storage."""

    def __init__(self):
        """Initialize the task service with empty storage."""
        self._tasks: Dict[int, Task] = {}
        self._next_id = 1

    def _generate_id(self) -> int:
        """Generate a unique ID for a new task."""
        new_id = self._next_id
        self._next_id += 1
        return new_id

    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        """Add a new task with the given title and description."""
        task_id = self._generate_id()
        task = Task(id=task_id, title=title, description=description, status=TaskStatus.PENDING)
        self._tasks[task_id] = task
        return task

    def get_task(self, task_id: int) -> Optional[Task]:
        """Get a task by its ID."""
        return self._tasks.get(task_id)

    def get_all_tasks(self) -> List[Task]:
        """Get all tasks."""
        return list(self._tasks.values())

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Optional[Task]:
        """Update a task's title and/or description."""
        if task_id not in self._tasks:
            return None

        task = self._tasks[task_id]
        if title is not None:
            task.title = title
        if description is not None:
            task.description = description

        return task

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by its ID."""
        if task_id not in self._tasks:
            return False

        del self._tasks[task_id]
        return True

    def complete_task(self, task_id: int) -> Optional[Task]:
        """Mark a task as completed."""
        if task_id not in self._tasks:
            return None

        task = self._tasks[task_id]
        task.status = TaskStatus.COMPLETED
        return task

    def incomplete_task(self, task_id: int) -> Optional[Task]:
        """Mark a task as pending."""
        if task_id not in self._tasks:
            return None

        task = self._tasks[task_id]
        task.status = TaskStatus.PENDING
        return task

    def get_next_id(self) -> int:
        """Get the next available ID."""
        return self._next_id