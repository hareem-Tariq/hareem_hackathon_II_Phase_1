"""
Task T-006: Add Task Command

Implements command to add new tasks.
Supports title-only or title+description.
"""

from src.commands.base import Command
from src.ui import formatter


class AddCommand(Command):
    """
    Command to add a new task.
    
    Usage: add <title> [description]
    """
    
    def validate_args(self, args: list[str]) -> None:
        """
        Validate add command arguments.
        
        Args:
            args: Command arguments [title, description?]
        
        Raises:
            ValueError: If arguments are invalid
        """
        if len(args) < 1:
            raise ValueError("Missing required argument: title")
        
        if len(args) > 2:
            raise ValueError("Too many arguments. Usage: add <title> [description]")
        
        # Title validation will be done by Task model during creation
    
    def execute(self, args: list[str]) -> str:
        """
        Execute add command.
        
        Args:
            args: Command arguments [title, description?]
        
        Returns:
            Success message with task details
        
        Raises:
            ValueError: If task creation fails
        """
        self.validate_args(args)
        
        title = args[0]
        description = args[1] if len(args) > 1 else ""
        
        task = self.task_store.add_task(title, description)
        
        # Format success message with task details
        status = "Complete" if task.completed else "Incomplete"
        message = f"""Task added successfully
  ID: {task.id}
  Title: {task.title}
  Description: {task.description}
  Status: {status}"""
        
        return formatter.format_success(message)
