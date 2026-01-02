#!/usr/bin/env python3
"""
Todo CLI Application
A command-line Todo app that maintains tasks only in memory and supports full task lifecycle operations.
"""

import sys
import argparse
import os
from typing import Optional

# Add the project root to the Python path to allow imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from src.services.task_service import TaskService
from src.lib.validators import validate_required_args_for_command


def display_help():
    """Display help information for the CLI application."""
    help_text = """
Todo CLI Application

Available commands:
  add          Add a new task
    --title TITLE         (required) Task title
    --description DESC    (optional) Task description

  list         List all tasks

  update       Update an existing task
    --id ID               (required) Task ID
    --title TITLE         (optional) New task title
    --description DESC    (optional) New task description

  delete       Delete a task
    --id ID               (required) Task ID

  complete     Mark a task as complete
    --id ID               (required) Task ID

  incomplete   Mark a task as incomplete
    --id ID               (required) Task ID

Examples:
  python main.py add --title "Buy groceries" --description "Milk, bread, eggs"
  python main.py list
  python main.py update --id 1 --title "Buy groceries and fruits"
  python main.py complete --id 1
  python main.py delete --id 1
"""
    print(help_text)


def main():
    """Main entry point for the Todo CLI application."""
    parser = argparse.ArgumentParser(
        description="Todo CLI Application",
        add_help=False  # We'll handle help ourselves
    )
    parser.add_argument("command", nargs='?', help="Command to execute: add, list, update, delete, complete, incomplete")
    parser.add_argument("--title", help="Task title")
    parser.add_argument("--description", help="Task description")
    parser.add_argument("--id", type=int, help="Task ID")
    parser.add_argument("-h", "--help", action="store_true", help="Show help message")

    args = parser.parse_args()

    # Show help if requested or if no command provided
    if args.help or not args.command:
        display_help()
        return

    # Initialize the task service
    task_service = TaskService()

    # Validate required arguments for the command
    is_valid, error_msg = validate_required_args_for_command(args.command, {
        'title': args.title,
        'description': args.description,
        'id': args.id
    })

    if not is_valid:
        print(f"Error: {error_msg}")
        sys.exit(1)

    # Execute the command
    if args.command == "add":
        try:
            task = task_service.add_task(args.title, args.description)
            print(f"Task added successfully with ID: {task.id}")
        except ValueError as e:
            print(f"Error: {e}")
            sys.exit(1)
    elif args.command == "list":
        tasks = task_service.get_all_tasks()
        if not tasks:
            print("No tasks found.")
        else:
            for task in tasks:
                print(f"[{task.id}] {task.title} — {task.status.value}")
                if task.description:
                    print(f"    {task.description}")
    elif args.command == "update":
        updated_task = task_service.update_task(args.id, args.title, args.description)
        if updated_task:
            print("Task updated successfully")
        else:
            print(f"Error: Task with ID {args.id} not found")
            sys.exit(1)
    elif args.command == "delete":
        if task_service.delete_task(args.id):
            print(f"Task with ID {args.id} deleted successfully")
        else:
            print(f"Error: Task with ID {args.id} not found")
            sys.exit(1)
    elif args.command == "complete":
        completed_task = task_service.complete_task(args.id)
        if completed_task:
            print(f"Task marked as completed")
        else:
            print(f"Error: Task with ID {args.id} not found")
            sys.exit(1)
    elif args.command == "incomplete":
        incomplete_task = task_service.incomplete_task(args.id)
        if incomplete_task:
            print(f"Task marked as pending")
        else:
            print(f"Error: Task with ID {args.id} not found")
            sys.exit(1)
    else:
        print(f"Unknown command: {args.command}")
        display_help()
        sys.exit(1)


if __name__ == "__main__":
    main()