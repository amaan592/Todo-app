#!/usr/bin/env python3
"""
Demo script to showcase the Todo CLI application functionality
"""

import os
import sys

# Add the project root to the Python path to allow imports
sys.path.insert(0, os.path.dirname(__file__))

from src.services.task_service import TaskService

def demo_functionality():
    print("=== Todo In-Memory Console Application Demo ===\n")

    # Initialize the task service
    service = TaskService()

    print("1. Adding tasks...")
    task1 = service.add_task("Buy groceries", "Milk, bread, eggs")
    print(f"   Added: [{task1.id}] {task1.title} — {task1.status.value}")
    print(f"      {task1.description}")

    task2 = service.add_task("Complete project", "Finish the todo app implementation")
    print(f"   Added: [{task2.id}] {task2.title} — {task2.status.value}")
    print(f"      {task2.description}")

    print("\n2. Listing all tasks...")
    all_tasks = service.get_all_tasks()
    for task in all_tasks:
        print(f"   [{task.id}] {task.title} — {task.status.value}")
        if task.description:
            print(f"      {task.description}")

    print("\n3. Updating a task...")
    updated_task = service.update_task(task1.id, "Buy groceries and fruits", "Milk, bread, eggs, apples")
    print(f"   Updated: [{updated_task.id}] {updated_task.title} — {updated_task.status.value}")
    print(f"      {updated_task.description}")

    print("\n4. Marking a task as complete...")
    completed_task = service.complete_task(task2.id)
    print(f"   Completed: [{completed_task.id}] {completed_task.title} — {completed_task.status.value}")

    print("\n5. Listing all tasks after updates...")
    all_tasks = service.get_all_tasks()
    for task in all_tasks:
        print(f"   [{task.id}] {task.title} — {task.status.value}")
        if task.description:
            print(f"      {task.description}")

    print("\n6. Marking a task as incomplete...")
    incomplete_task = service.incomplete_task(task2.id)
    print(f"   Marked as incomplete: [{incomplete_task.id}] {incomplete_task.title} — {incomplete_task.status.value}")

    print("\n7. Deleting a task...")
    delete_result = service.delete_task(task1.id)
    if delete_result:
        print(f"   Deleted task with ID {task1.id}")

    print("\n8. Final list of tasks...")
    final_tasks = service.get_all_tasks()
    if final_tasks:
        for task in final_tasks:
            print(f"   [{task.id}] {task.title} — {task.status.value}")
            if task.description:
                print(f"      {task.description}")
    else:
        print("   No tasks remaining.")

    print("\n=== Demo completed successfully! ===")
    print("\nNote: This is an in-memory application, so data does not persist")
    print("between separate command executions. Each run starts fresh.")

if __name__ == "__main__":
    demo_functionality()