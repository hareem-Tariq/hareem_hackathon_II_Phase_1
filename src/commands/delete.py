"""
Task T-009: Delete Task Command

Implements command to delete tasks by ID.
Permanently removes task from storage.
"""

from src.commands.base import Command
from src.ui import formatter


class DeleteCommand(Command):
    """
    Command to delete a task.
    
    Usage: delete <id>
    """
    
    def validate_args(self, args: list[str]) -> None:
        """
        Validate delete command arguments.
        
        Args:
            args: Command arguments [id]
        
        Raises:
            ValueError: If arguments are invalid
        """
        if len(args) < 1:
            raise ValueError("Missing required argument: id")
        
        if len(args) > 1:
            raise ValueError("Too many arguments. Usage: delete <id>")
        
        # Validate ID
        try:
            task_id = int(args[0])
            if task_id <= 0:
                raise ValueError("Task ID must be a positive integer")
        except ValueError as e:
            if "invalid literal" in str(e):
                raise ValueError("Task ID must be a positive integer")
            raise
    
    def execute(self, args: list[str]) -> str:
        """
        Execute delete command.
        
        Args:
            args: Command arguments [id]
        
        Returns:
            Success message with deleted task info
        
        Raises:
            ValueError: If task not found
        """
        self.validate_args(args)
        
        task_id = int(args[0])
        task = self.task_store.delete_task(task_id)
        
        if task is None:
            raise ValueError(f"Task with ID {task_id} not found")
        
        # Format success message with deleted task info
        message = f"""Task deleted successfully
  ID: {task.id}
  Title: {task.title}"""
        
        return formatter.format_success(message)
