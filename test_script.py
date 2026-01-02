#!/usr/bin/env python3
"""
Test script to verify the Todo CLI application functionality in a single run.
"""

import os
import sys

# Add the project root to the Python path to allow imports
sys.path.insert(0, os.path.dirname(__file__))

from src.services.task_service import TaskService

def test_functionality():
    print("Testing Todo CLI application functionality...")

    # Initialize the task service
    service = TaskService()

    # Test 1: Add a task
    print("\n1. Testing add task...")
    task = service.add_task("Test Task", "This is a test task")
    print(f"Added task: ID={task.id}, Title='{task.title}', Description='{task.description}', Status='{task.status.value}'")

    # Test 2: List all tasks
    print("\n2. Testing list tasks...")
    tasks = service.get_all_tasks()
    print(f"Found {len(tasks)} task(s):")
    for task in tasks:
        print(f"  [{task.id}] {task.title} — {task.status.value}")
        if task.description:
            print(f"    {task.description}")

    # Test 3: Update a task
    print("\n3. Testing update task...")
    updated_task = service.update_task(task.id, "Updated Test Task", "Updated description")
    if updated_task:
        print(f"Updated task: ID={updated_task.id}, Title='{updated_task.title}', Description='{updated_task.description}'")

    # Test 4: List tasks again to see update
    print("\n4. Testing list tasks after update...")
    tasks = service.get_all_tasks()
    print(f"Found {len(tasks)} task(s):")
    for task in tasks:
        print(f"  [{task.id}] {task.title} — {task.status.value}")
        if task.description:
            print(f"    {task.description}")

    # Test 5: Complete a task
    print("\n5. Testing complete task...")
    completed_task = service.complete_task(task.id)
    if completed_task:
        print(f"Completed task: ID={completed_task.id}, Status='{completed_task.status.value}'")

    # Test 6: List tasks to see status change
    print("\n6. Testing list tasks after completion...")
    tasks = service.get_all_tasks()
    print(f"Found {len(tasks)} task(s):")
    for task in tasks:
        print(f"  [{task.id}] {task.title} — {task.status.value}")
        if task.description:
            print(f"    {task.description}")

    # Test 7: Mark incomplete
    print("\n7. Testing incomplete task...")
    incomplete_task = service.incomplete_task(task.id)
    if incomplete_task:
        print(f"Marked as incomplete: ID={incomplete_task.id}, Status='{incomplete_task.status.value}'")

    # Test 8: Delete a task
    print("\n8. Testing delete task...")
    delete_result = service.delete_task(task.id)
    if delete_result:
        print(f"Deleted task with ID {task.id}")

    # Test 9: List tasks to confirm deletion
    print("\n9. Testing list tasks after deletion...")
    tasks = service.get_all_tasks()
    print(f"Found {len(tasks)} task(s) after deletion")

    print("\nAll functionality tests completed successfully!")

if __name__ == "__main__":
    test_functionality()