"""
Pytest configuration for the Todo CLI application tests.
"""
import pytest
from src.services.task_service import TaskService


@pytest.fixture
def task_service():
    """Create a fresh TaskService instance for each test."""
    return TaskService()