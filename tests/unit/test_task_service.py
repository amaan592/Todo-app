"""
Unit tests for the TaskService class.
"""

import pytest
from src.services.task_service import TaskService
from src.models.task import Task, TaskStatus


class TestTaskService:
    """Test cases for TaskService functionality."""

    def test_add_task_creates_task_with_correct_attributes(self):
        """Test that adding a task creates it with correct attributes."""
        service = TaskService()
        title = "Test Task"
        description = "Test Description"

        task = service.add_task(title, description)

        assert task.id == 1
        assert task.title == title
        assert task.description == description
        assert task.status == TaskStatus.PENDING

    def test_add_task_without_description(self):
        """Test that adding a task without description works."""
        service = TaskService()
        title = "Test Task"

        task = service.add_task(title)

        assert task.id == 1
        assert task.title == title
        assert task.description is None
        assert task.status == TaskStatus.PENDING

    def test_add_multiple_tasks_gets_unique_ids(self):
        """Test that multiple tasks get unique IDs."""
        service = TaskService()

        task1 = service.add_task("Task 1")
        task2 = service.add_task("Task 2")

        assert task1.id == 1
        assert task2.id == 2

    def test_get_all_tasks_returns_all_tasks(self):
        """Test that get_all_tasks returns all added tasks."""
        service = TaskService()

        service.add_task("Task 1")
        service.add_task("Task 2")

        tasks = service.get_all_tasks()

        assert len(tasks) == 2
        assert tasks[0].id == 1
        assert tasks[1].id == 2

    def test_get_task_by_id_returns_correct_task(self):
        """Test that get_task returns the correct task by ID."""
        service = TaskService()
        added_task = service.add_task("Test Task")

        retrieved_task = service.get_task(added_task.id)

        assert retrieved_task is not None
        assert retrieved_task.id == added_task.id
        assert retrieved_task.title == added_task.title

    def test_get_task_by_invalid_id_returns_none(self):
        """Test that get_task returns None for invalid ID."""
        service = TaskService()

        retrieved_task = service.get_task(999)

        assert retrieved_task is None

    def test_update_task_modifies_attributes(self):
        """Test that update_task modifies task attributes."""
        service = TaskService()
        original_task = service.add_task("Original Title", "Original Description")

        updated_task = service.update_task(original_task.id, "New Title", "New Description")

        assert updated_task is not None
        assert updated_task.title == "New Title"
        assert updated_task.description == "New Description"

    def test_update_task_partial_modification(self):
        """Test that update_task can modify just title or description."""
        service = TaskService()
        original_task = service.add_task("Original Title", "Original Description")

        # Update only the title
        updated_task = service.update_task(original_task.id, title="New Title")

        assert updated_task is not None
        assert updated_task.title == "New Title"
        assert updated_task.description == "Original Description"  # Should remain unchanged

    def test_update_task_invalid_id_returns_none(self):
        """Test that update_task returns None for invalid ID."""
        service = TaskService()

        result = service.update_task(999, "New Title")

        assert result is None

    def test_delete_task_removes_task(self):
        """Test that delete_task removes the task."""
        service = TaskService()
        task = service.add_task("Test Task")

        result = service.delete_task(task.id)

        assert result is True
        assert service.get_task(task.id) is None

    def test_delete_task_invalid_id_returns_false(self):
        """Test that delete_task returns False for invalid ID."""
        service = TaskService()

        result = service.delete_task(999)

        assert result is False

    def test_complete_task_changes_status(self):
        """Test that complete_task changes task status to completed."""
        service = TaskService()
        task = service.add_task("Test Task")

        completed_task = service.complete_task(task.id)

        assert completed_task is not None
        assert completed_task.status == TaskStatus.COMPLETED

    def test_complete_task_invalid_id_returns_none(self):
        """Test that complete_task returns None for invalid ID."""
        service = TaskService()

        result = service.complete_task(999)

        assert result is None

    def test_incomplete_task_changes_status(self):
        """Test that incomplete_task changes task status to pending."""
        service = TaskService()
        task = service.add_task("Test Task")
        service.complete_task(task.id)  # First complete the task

        incomplete_task = service.incomplete_task(task.id)

        assert incomplete_task is not None
        assert incomplete_task.status == TaskStatus.PENDING

    def test_incomplete_task_invalid_id_returns_none(self):
        """Test that incomplete_task returns None for invalid ID."""
        service = TaskService()

        result = service.incomplete_task(999)

        assert result is None

    def test_get_all_tasks_empty_list(self):
        """Test that get_all_tasks returns an empty list when no tasks exist."""
        service = TaskService()

        tasks = service.get_all_tasks()

        assert tasks == []

    def test_get_all_tasks_returns_all_added_tasks(self):
        """Test that get_all_tasks returns all added tasks."""
        service = TaskService()
        task1 = service.add_task("Task 1")
        task2 = service.add_task("Task 2", "Description for task 2")

        tasks = service.get_all_tasks()

        assert len(tasks) == 2
        assert task1 in tasks
        assert task2 in tasks
        # Verify they're in order of creation
        assert tasks[0].id == 1
        assert tasks[1].id == 2

    def test_acceptance_scenario_add_task_creates_with_correct_attributes(self):
        """Test acceptance scenario 1: Add task with title and description creates new task with unique ID and pending status."""
        service = TaskService()

        task = service.add_task("Acceptance Test Task", "Acceptance test description")

        # Verify the task has the correct attributes
        assert task.id == 1  # First task should have ID 1
        assert task.title == "Acceptance Test Task"
        assert task.description == "Acceptance test description"
        assert task.status.value == "pending"  # Default status should be pending

    def test_acceptance_scenario_list_shows_all_task_attributes(self):
        """Test acceptance scenario 2: List command shows all tasks with ID, title, description, and status."""
        service = TaskService()

        # Add a few tasks with different attributes
        task1 = service.add_task("Task 1", "Description for task 1")
        task2 = service.add_task("Task 2")  # No description
        task3 = service.add_task("Task 3", "Description for task 3")
        service.complete_task(task3.id)  # Change status of task 3

        # Get all tasks
        tasks = service.get_all_tasks()

        # Verify all tasks are returned
        assert len(tasks) == 3

        # Verify each task has the correct attributes
        task_dict = {task.id: task for task in tasks}

        # Check task 1
        assert 1 in task_dict
        assert task_dict[1].title == "Task 1"
        assert task_dict[1].description == "Description for task 1"
        assert task_dict[1].status.value == "pending"

        # Check task 2
        assert 2 in task_dict
        assert task_dict[2].title == "Task 2"
        assert task_dict[2].description is None  # No description
        assert task_dict[2].status.value == "pending"

        # Check task 3
        assert 3 in task_dict
        assert task_dict[3].title == "Task 3"
        assert task_dict[3].description == "Description for task 3"
        assert task_dict[3].status.value == "completed"  # Changed to completed

    def test_acceptance_scenario_update_modifies_task_details(self):
        """Test acceptance scenario 1: Update command with valid ID modifies task details."""
        service = TaskService()

        # Add a task first
        original_task = service.add_task("Original Title", "Original Description")

        # Update the task with new details
        updated_task = service.update_task(original_task.id, "Updated Title", "Updated Description")

        # Verify the update was successful
        assert updated_task is not None
        assert updated_task.id == original_task.id  # ID should remain the same
        assert updated_task.title == "Updated Title"  # Title should be updated
        assert updated_task.description == "Updated Description"  # Description should be updated
        assert updated_task.status == original_task.status  # Status should remain the same

        # Verify that getting the task again reflects the changes
        retrieved_task = service.get_task(original_task.id)
        assert retrieved_task is not None
        assert retrieved_task.title == "Updated Title"
        assert retrieved_task.description == "Updated Description"

    def test_acceptance_scenario_delete_removes_task_from_list(self):
        """Test acceptance scenario 2: Delete command with task ID removes task from list."""
        service = TaskService()

        # Add multiple tasks
        task1 = service.add_task("Task 1", "Description 1")
        task2 = service.add_task("Task 2", "Description 2")
        task3 = service.add_task("Task 3", "Description 3")

        # Verify all tasks exist initially
        all_tasks_before = service.get_all_tasks()
        assert len(all_tasks_before) == 3
        task_ids_before = [task.id for task in all_tasks_before]
        assert task1.id in task_ids_before
        assert task2.id in task_ids_before
        assert task3.id in task_ids_before

        # Delete one task
        delete_result = service.delete_task(task2.id)
        assert delete_result is True  # Deletion should be successful

        # Verify the deleted task is gone but others remain
        all_tasks_after = service.get_all_tasks()
        assert len(all_tasks_after) == 2  # Should have 2 tasks remaining

        task_ids_after = [task.id for task in all_tasks_after]
        assert task1.id in task_ids_after  # Task 1 should still exist
        assert task2.id not in task_ids_after  # Task 2 should be deleted
        assert task3.id in task_ids_after  # Task 3 should still exist

        # Verify the specific task cannot be retrieved
        deleted_task = service.get_task(task2.id)
        assert deleted_task is None

    def test_acceptance_scenario_complete_changes_pending_to_completed(self):
        """Test acceptance scenario 1: Complete command changes pending task to completed."""
        service = TaskService()

        # Add a task (should start as pending by default)
        task = service.add_task("Test Task", "Test Description")
        assert task.status.value == "pending"  # Verify it starts as pending

        # Complete the task
        completed_task = service.complete_task(task.id)

        # Verify the completion was successful
        assert completed_task is not None
        assert completed_task.id == task.id  # Same task
        assert completed_task.status.value == "completed"  # Status should now be completed

        # Verify the change is persistent when retrieving the task again
        retrieved_task = service.get_task(task.id)
        assert retrieved_task.status.value == "completed"

    def test_acceptance_scenario_incomplete_changes_completed_to_pending(self):
        """Test acceptance scenario 2: Incomplete command changes completed task to pending."""
        service = TaskService()

        # Add a task and complete it first
        task = service.add_task("Test Task", "Test Description")
        assert task.status.value == "pending"  # Should start as pending

        # Complete the task
        completed_task = service.complete_task(task.id)
        assert completed_task.status.value == "completed"  # Should now be completed

        # Mark the task as incomplete
        incomplete_task = service.incomplete_task(task.id)

        # Verify the incomplete operation was successful
        assert incomplete_task is not None
        assert incomplete_task.id == task.id  # Same task
        assert incomplete_task.status.value == "pending"  # Status should now be pending again

        # Verify the change is persistent when retrieving the task again
        retrieved_task = service.get_task(task.id)
        assert retrieved_task.status.value == "pending"

    def test_update_task_with_invalid_id_returns_none(self):
        """Test that updating a task with an invalid ID returns None."""
        service = TaskService()

        # Try to update a task with an ID that doesn't exist
        result = service.update_task(999, "New Title", "New Description")

        assert result is None

    def test_delete_task_with_invalid_id_returns_false(self):
        """Test that deleting a task with an invalid ID returns False."""
        service = TaskService()

        # Try to delete a task with an ID that doesn't exist
        result = service.delete_task(999)

        assert result is False

    def test_complete_task_with_invalid_id_returns_none(self):
        """Test that completing a task with an invalid ID returns None."""
        service = TaskService()

        # Try to complete a task with an ID that doesn't exist
        result = service.complete_task(999)

        assert result is None

    def test_incomplete_task_with_invalid_id_returns_none(self):
        """Test that marking a task as incomplete with an invalid ID returns None."""
        service = TaskService()

        # Try to mark as incomplete a task with an ID that doesn't exist
        result = service.incomplete_task(999)

        assert result is None

    def test_get_task_with_invalid_id_returns_none(self):
        """Test that getting a task with an invalid ID returns None."""
        service = TaskService()

        # Try to get a task with an ID that doesn't exist
        result = service.get_task(999)

        assert result is None

    def test_edge_case_empty_title_validation(self):
        """Test edge case: Adding a task with an empty title should raise ValueError."""
        service = TaskService()

        with pytest.raises(ValueError):
            service.add_task("")

    def test_edge_case_whitespace_only_title(self):
        """Test edge case: Adding a task with whitespace-only title should raise ValueError."""
        service = TaskService()

        with pytest.raises(ValueError):
            service.add_task("   ")

    def test_edge_case_none_title(self):
        """Test edge case: Adding a task with None title should raise ValueError."""
        service = TaskService()

        with pytest.raises(ValueError):
            service.add_task(None)

    def test_edge_case_negative_task_id(self):
        """Test edge case: Attempting to retrieve a task with negative ID should return None."""
        service = TaskService()

        result = service.get_task(-1)
        assert result is None

    def test_edge_case_zero_task_id(self):
        """Test edge case: Attempting to retrieve a task with zero ID should return None."""
        service = TaskService()

        result = service.get_task(0)
        assert result is None

    def test_edge_case_large_task_id(self):
        """Test edge case: Attempting to retrieve a task with very large ID should return None."""
        service = TaskService()

        result = service.get_task(999999)
        assert result is None

    def test_edge_case_task_with_empty_description(self):
        """Test edge case: Adding a task with empty description should work."""
        service = TaskService()

        task = service.add_task("Test Task", "")
        assert task.title == "Test Task"
        assert task.description == ""

    def test_error_handling_missing_title_argument(self):
        """Test error handling for missing title argument in add_task."""
        service = TaskService()

        # Test that add_task with no title raises an error
        with pytest.raises(ValueError):
            service.add_task("")  # Empty title

        with pytest.raises(ValueError):
            service.add_task("   ")  # Whitespace-only title

        # Test with None title
        with pytest.raises(ValueError):
            service.add_task(None)

    def test_final_validation_all_success_criteria_met(self):
        """Final validation that all success criteria from specification are met."""
        service = TaskService()

        # 1. Verify all CRUD operations work (add, view, update, delete)
        # Add a task
        task = service.add_task("Final Validation Task", "Testing all success criteria")
        assert task is not None
        assert task.title == "Final Validation Task"
        assert task.description == "Testing all success criteria"
        assert task.status.value == "pending"

        # View the task (get single and get all)
        retrieved_task = service.get_task(task.id)
        assert retrieved_task is not None
        assert retrieved_task.id == task.id

        all_tasks = service.get_all_tasks()
        assert len(all_tasks) == 1

        # Update the task
        updated_task = service.update_task(task.id, "Updated Final Validation Task", "Updated description")
        assert updated_task is not None
        assert updated_task.title == "Updated Final Validation Task"

        # Mark as complete
        completed_task = service.complete_task(task.id)
        assert completed_task is not None
        assert completed_task.status.value == "completed"

        # Mark as incomplete
        incomplete_task = service.incomplete_task(task.id)
        assert incomplete_task is not None
        assert incomplete_task.status.value == "pending"

        # Delete the task
        delete_result = service.delete_task(task.id)
        assert delete_result is True

        # 2. Verify invalid inputs are handled gracefully
        # Try to update non-existent task
        update_result = service.update_task(999, "New Title")
        assert update_result is None

        # Try to delete non-existent task
        delete_result = service.delete_task(999)
        assert delete_result is False

        # Try to complete non-existent task
        complete_result = service.complete_task(999)
        assert complete_result is None

        # Try to get non-existent task
        get_result = service.get_task(999)
        assert get_result is None

        # 3. Verify status transitions work correctly
        # Add a new task for status testing
        status_task = service.add_task("Status Test Task")
        assert status_task.status.value == "pending"

        # Complete it
        completed = service.complete_task(status_task.id)
        assert completed.status.value == "completed"

        # Make it incomplete again
        incomplete = service.incomplete_task(status_task.id)
        assert incomplete.status.value == "pending"

        # 4. All operations completed successfully
        assert True  # If we reach this point, all validations passed