"""
Task model representing a todo item with id, title, description, and status.
"""

from dataclasses import dataclass
from enum import Enum
from typing import Optional


class TaskStatus(Enum):
    """Enumeration for task status."""
    PENDING = "pending"
    COMPLETED = "completed"


@dataclass
class Task:
    """Represents a user's todo item with a unique integer ID, required title string,
    optional description string, and status enum (pending/completed)."""

    id: int
    title: str
    description: Optional[str] = None
    status: TaskStatus = TaskStatus.PENDING

    def __post_init__(self):
        """Validate the task after initialization."""
        if not self.title or not self.title.strip():
            raise ValueError("Task title must not be empty")
        if not isinstance(self.id, int) or self.id <= 0:
            raise ValueError("Task ID must be a positive integer")