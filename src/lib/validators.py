"""
Validation utilities for the Todo CLI application.
"""


def validate_task_title(title: str) -> bool:
    """Validate that a task title is not empty."""
    if not title or not title.strip():
        return False
    return True


def validate_task_id(task_id: int) -> bool:
    """Validate that a task ID is a positive integer."""
    if not isinstance(task_id, int) or task_id <= 0:
        return False
    return True


def validate_required_args_for_command(command: str, args: dict) -> tuple[bool, str]:
    """Validate required arguments for different commands."""
    if command == "add":
        if not args.get("title"):
            return False, "Title is required for add command"
        if not validate_task_title(args["title"]):
            return False, "Task title must not be empty"
    elif command in ["update", "delete", "complete", "incomplete"]:
        if args.get("id") is None:
            return False, f"ID is required for {command} command"
        if not validate_task_id(args["id"]):
            return False, f"Invalid task ID: {args['id']}"
    elif command == "list":
        # No required arguments for list command
        pass
    else:
        return False, f"Unknown command: {command}"

    return True, ""


def validate_add_command(title: str, description: str = None) -> tuple[bool, str]:
    """Validate arguments for the add command."""
    if not validate_task_title(title):
        return False, "Task title must not be empty"

    # Description is optional, but if provided, it should be a string
    if description is not None and not isinstance(description, str):
        return False, "Task description must be a string if provided"

    return True, ""


def validate_update_command(task_id: int, title: str = None, description: str = None) -> tuple[bool, str]:
    """Validate arguments for the update command."""
    if not validate_task_id(task_id):
        return False, f"Invalid task ID: {task_id}"

    # If title is provided, validate it
    if title is not None and not validate_task_title(title):
        return False, "Task title must not be empty if provided"

    # If description is provided, validate it's a string
    if description is not None and not isinstance(description, str):
        return False, "Task description must be a string if provided"

    return True, ""