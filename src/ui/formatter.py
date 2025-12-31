"""
Task T-004: UI Formatter

Output formatting functions for consistent display.
Provides visual indicators and formatted messages.
"""

from src.models.task import Task


def format_task_list(tasks: list[Task]) -> str:
    """
    Format a list of tasks for display.
    
    Args:
        tasks: List of Task objects
    
    Returns:
        Formatted task list string
    """
    if not tasks:
        return "No tasks found. Add a task to get started!"
    
    lines = ["Tasks:"]
    for task in tasks:
        checkbox = "[✓]" if task.completed else "[ ]"
        lines.append(f"  [{task.id}] {checkbox} {task.title}")
    
    return "\n".join(lines)


def format_task_detail(task: Task) -> str:
    """
    Format a single task's details for display.
    
    Args:
        task: Task object
    
    Returns:
        Formatted task details string
    """
    status = "Complete" if task.completed else "Incomplete"
    
    lines = [
        "Task Details:",
        f"  ID: {task.id}",
        f"  Title: {task.title}",
        f"  Description: {task.description}",
        f"  Status: {status}"
    ]
    
    return "\n".join(lines)


def format_success(message: str) -> str:
    """
    Format a success message.
    
    Args:
        message: Success message text
    
    Returns:
        Formatted success message with checkmark
    """
    return f"✓ {message}"


def format_error(message: str) -> str:
    """
    Format an error message.
    
    Args:
        message: Error message text
    
    Returns:
        Formatted error message with X marker
    """
    return f"✗ Error: {message}"


def format_welcome() -> str:
    """
    Format welcome banner.
    
    Returns:
        Welcome message
    """
    return """
╔════════════════════════════════════════╗
║     Todo Phase 1 Console App           ║
║     In-Memory Task Manager             ║
╚════════════════════════════════════════╝

Type 'help' for available commands.
Type 'quit' or 'exit' to close the application.
"""


def format_goodbye() -> str:
    """
    Format goodbye message.
    
    Returns:
        Goodbye message
    """
    return "\nGoodbye! Your tasks were stored in memory only and are now cleared.\n"


def format_help() -> str:
    """
    Format help text with command reference.
    
    Returns:
        Help text with all available commands
    """
    return """
Available Commands:
  add <title> [description]           Add a new task
  list                                Show all tasks
  list <id>                           Show specific task details
  update <id> title <new_title>       Update task title
  update <id> description <new_desc>  Update task description
  delete <id>                         Delete a task
  complete <id>                       Mark task as complete
  incomplete <id>                     Mark task as incomplete
  help                                Show this help message
  quit / exit                         Exit the application

Examples:
  add "Buy groceries"
  add "Write report" "Complete quarterly sales report by Friday"
  list
  list 2
  update 1 title "Buy groceries and cook dinner"
  update 2 description "Q4 sales report - include regional breakdowns"
  complete 3
  incomplete 3
  delete 1
"""
