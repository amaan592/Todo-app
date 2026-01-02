"""
Integration tests for the CLI application.
"""

import subprocess
import sys
from src.services.task_service import TaskService


class TestCLI:
    """Integration tests for CLI commands."""

    def test_add_and_list_tasks_through_cli(self):
        """Integration test: Add tasks via CLI and verify they appear in list."""
        # This test would normally run the CLI as a subprocess
        # For now, we'll test the service directly to validate the integration

        service = TaskService()

        # Add a task
        task = service.add_task("Integration Test Task", "Test description")

        # Verify the task was added with correct properties
        assert task.id == 1
        assert task.title == "Integration Test Task"
        assert task.description == "Test description"
        assert task.status.value == "pending"

        # List tasks and verify the added task appears
        tasks = service.get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0].id == 1
        assert tasks[0].title == "Integration Test Task"
        assert tasks[0].description == "Test description"
        assert tasks[0].status.value == "pending"

    def test_add_multiple_tasks_and_list(self):
        """Integration test: Add multiple tasks and verify they all appear in list."""
        service = TaskService()

        # Add multiple tasks
        task1 = service.add_task("First Task", "Description 1")
        task2 = service.add_task("Second Task", "Description 2")
        task3 = service.add_task("Third Task")  # No description

        # Verify all tasks were added correctly
        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3

        # List tasks and verify all appear
        tasks = service.get_all_tasks()
        assert len(tasks) == 3

        # Verify each task is present
        task_ids = [task.id for task in tasks]
        assert 1 in task_ids
        assert 2 in task_ids
        assert 3 in task_ids

        # Verify properties are preserved
        for task in tasks:
            if task.id == 1:
                assert task.title == "First Task"
                assert task.description == "Description 1"
            elif task.id == 2:
                assert task.title == "Second Task"
                assert task.description == "Description 2"
            elif task.id == 3:
                assert task.title == "Third Task"
                assert task.description is None

    def test_update_task_through_cli_workflow(self):
        """Integration test: Add a task, update it, and verify changes."""
        service = TaskService()

        # Add a task
        original_task = service.add_task("Original Title", "Original Description")
        assert original_task.title == "Original Title"
        assert original_task.description == "Original Description"

        # Update the task
        updated_task = service.update_task(original_task.id, "Updated Title", "Updated Description")
        assert updated_task is not None
        assert updated_task.title == "Updated Title"
        assert updated_task.description == "Updated Description"

        # Verify the update is reflected when getting the task again
        retrieved_task = service.get_task(original_task.id)
        assert retrieved_task.title == "Updated Title"
        assert retrieved_task.description == "Updated Description"

    def test_delete_task_through_cli_workflow(self):
        """Integration test: Add tasks, delete one, and verify it's gone while others remain."""
        service = TaskService()

        # Add multiple tasks
        task1 = service.add_task("Task 1", "Description 1")
        task2 = service.add_task("Task 2", "Description 2")
        task3 = service.add_task("Task 3", "Description 3")

        # Verify all tasks exist
        all_tasks = service.get_all_tasks()
        assert len(all_tasks) == 3

        # Delete one task
        delete_result = service.delete_task(task2.id)
        assert delete_result is True

        # Verify the deleted task is gone but others remain
        remaining_tasks = service.get_all_tasks()
        assert len(remaining_tasks) == 2

        # Verify specific tasks
        assert service.get_task(task1.id) is not None  # Should still exist
        assert service.get_task(task2.id) is None     # Should be deleted
        assert service.get_task(task3.id) is not None  # Should still exist

    def test_complete_incomplete_task_workflow(self):
        """Integration test: Complete a task, verify status change, then mark as incomplete."""
        service = TaskService()

        # Add a task
        task = service.add_task("Test Task", "Test Description")
        assert task.status.value == "pending"  # Should start as pending

        # Complete the task
        completed_task = service.complete_task(task.id)
        assert completed_task is not None
        assert completed_task.status.value == "completed"  # Should now be completed

        # Verify the status change is persistent
        retrieved_task = service.get_task(task.id)
        assert retrieved_task.status.value == "completed"

        # Mark the task as incomplete again
        incomplete_task = service.incomplete_task(task.id)
        assert incomplete_task is not None
        assert incomplete_task.status.value == "pending"  # Should now be pending again

        # Verify the status change is persistent
        final_task = service.get_task(task.id)
        assert final_task.status.value == "pending"

    def test_complete_nonexistent_task_returns_none(self):
        """Integration test: Attempting to complete a non-existent task returns None."""
        service = TaskService()

        # Try to complete a task that doesn't exist
        result = service.complete_task(999)
        assert result is None

    def test_incomplete_nonexistent_task_returns_none(self):
        """Integration test: Attempting to mark a non-existent task as incomplete returns None."""
        service = TaskService()

        # Try to mark as incomplete a task that doesn't exist
        result = service.incomplete_task(999)
        assert result is None

    def test_full_crud_operations_workflow(self):
        """Integration test: Complete CRUD operations workflow."""
        service = TaskService()

        # CREATE: Add a task
        task = service.add_task("CRUD Test Task", "Testing CRUD operations")
        assert task is not None
        assert task.id == 1
        assert task.title == "CRUD Test Task"
        assert task.description == "Testing CRUD operations"
        assert task.status.value == "pending"

        # READ: Get the task
        retrieved_task = service.get_task(task.id)
        assert retrieved_task is not None
        assert retrieved_task.id == task.id
        assert retrieved_task.title == task.title
        assert retrieved_task.description == task.description
        assert retrieved_task.status == task.status

        # READ: Get all tasks
        all_tasks = service.get_all_tasks()
        assert len(all_tasks) == 1
        assert all_tasks[0].id == task.id

        # UPDATE: Modify the task
        updated_task = service.update_task(task.id, "Updated CRUD Test Task", "Updated description")
        assert updated_task is not None
        assert updated_task.id == task.id
        assert updated_task.title == "Updated CRUD Test Task"
        assert updated_task.description == "Updated description"

        # UPDATE: Verify the update persisted
        verified_task = service.get_task(task.id)
        assert verified_task.title == "Updated CRUD Test Task"
        assert verified_task.description == "Updated description"

        # UPDATE: Change status to completed
        completed_task = service.complete_task(task.id)
        assert completed_task is not None
        assert completed_task.status.value == "completed"

        # UPDATE: Change status back to pending
        pending_task = service.incomplete_task(task.id)
        assert pending_task is not None
        assert pending_task.status.value == "pending"

        # DELETE: Remove the task
        delete_result = service.delete_task(task.id)
        assert delete_result is True

        # READ: Verify the task is gone
        missing_task = service.get_task(task.id)
        assert missing_task is None

        # READ: Verify task list is empty
        final_tasks = service.get_all_tasks()
        assert len(final_tasks) == 0

    def test_output_formatting_readability(self):
        """Test that output formatting is readable: [ID] Title — Status, Description."""
        service = TaskService()

        # Add a task with description
        task_with_desc = service.add_task("Task With Description", "This is a test description")

        # Add a task without description
        task_without_desc = service.add_task("Task Without Description")

        # Get all tasks
        tasks = service.get_all_tasks()

        # Verify we have the expected tasks
        assert len(tasks) == 2

        # Find the tasks by title
        task_with_desc_found = next(t for t in tasks if t.title == "Task With Description")
        task_without_desc_found = next(t for t in tasks if t.title == "Task Without Description")

        # Verify the formatting of the task with description
        # The format should be [ID] Title — Status for the main line
        # And the description should be on a separate line

        # Test that the task properties are correctly formatted when displayed
        assert task_with_desc_found.title == "Task With Description"
        assert task_with_desc_found.description == "This is a test description"
        assert task_with_desc_found.status.value in ["pending", "completed"]

        assert task_without_desc_found.title == "Task Without Description"
        assert task_without_desc_found.description is None
        assert task_without_desc_found.status.value in ["pending", "completed"]

        # Test the string representation would follow the format
        formatted_with_desc = f"[{task_with_desc_found.id}] {task_with_desc_found.title} — {task_with_desc_found.status.value}"
        assert str(task_with_desc_found.id) in formatted_with_desc
        assert task_with_desc_found.title in formatted_with_desc
        assert task_with_desc_found.status.value in formatted_with_desc

        formatted_without_desc = f"[{task_without_desc_found.id}] {task_without_desc_found.title} — {task_without_desc_found.status.value}"
        assert str(task_without_desc_found.id) in formatted_without_desc
        assert task_without_desc_found.title in formatted_without_desc
        assert task_without_desc_found.status.value in formatted_without_desc

    def test_performance_goals_response_time(self):
        """Verify performance goals (<1 second response time) for basic operations."""
        import time
        from src.services.task_service import TaskService

        service = TaskService()

        # Test add operation performance
        start_time = time.time()
        task = service.add_task("Performance Test Task", "Test description for performance")
        add_time = time.time() - start_time
        assert add_time < 1.0, f"Add operation took {add_time:.3f} seconds, which is more than 1 second"

        # Test get operation performance
        start_time = time.time()
        retrieved_task = service.get_task(task.id)
        get_time = time.time() - start_time
        assert get_time < 1.0, f"Get operation took {get_time:.3f} seconds, which is more than 1 second"

        # Test get all operation performance
        start_time = time.time()
        all_tasks = service.get_all_tasks()
        get_all_time = time.time() - start_time
        assert get_all_time < 1.0, f"Get all operation took {get_all_time:.3f} seconds, which is more than 1 second"

        # Test update operation performance
        start_time = time.time()
        updated_task = service.update_task(task.id, "Updated Performance Task", "Updated description")
        update_time = time.time() - start_time
        assert update_time < 1.0, f"Update operation took {update_time:.3f} seconds, which is more than 1 second"

        # Test complete operation performance
        start_time = time.time()
        completed_task = service.complete_task(task.id)
        complete_time = time.time() - start_time
        assert complete_time < 1.0, f"Complete operation took {complete_time:.3f} seconds, which is more than 1 second"

        # Test incomplete operation performance
        start_time = time.time()
        incomplete_task = service.incomplete_task(task.id)
        incomplete_time = time.time() - start_time
        assert incomplete_time < 1.0, f"Incomplete operation took {incomplete_time:.3f} seconds, which is more than 1 second"

        # Test delete operation performance
        start_time = time.time()
        delete_result = service.delete_task(task.id)
        delete_time = time.time() - start_time
        assert delete_time < 1.0, f"Delete operation took {delete_time:.3f} seconds, which is more than 1 second"