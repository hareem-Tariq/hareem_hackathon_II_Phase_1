"""
Task T-010: Complete/Incomplete Commands

Implements commands to toggle task completion status.
Two separate commands: complete and incomplete.
"""

from src.commands.base import Command
from src.ui import formatter


class CompleteCommand(Command):
    """
    Command to mark a task as complete.
    
    Usage: complete <id>
    """
    
    def validate_args(self, args: list[str]) -> None:
        """
        Validate complete command arguments.
        
        Args:
            args: Command arguments [id]
        
        Raises:
            ValueError: If arguments are invalid
        """
        if len(args) < 1:
            raise ValueError("Missing required argument: id")
        
        if len(args) > 1:
            raise ValueError("Too many arguments. Usage: complete <id>")
        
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
        Execute complete command.
        
        Args:
            args: Command arguments [id]
        
        Returns:
            Success message with updated status
        
        Raises:
            ValueError: If task not found
        """
        self.validate_args(args)
        
        task_id = int(args[0])
        task = self.task_store.toggle_complete(task_id, True)
        
        # Format success message
        message = f"""Task marked as complete
  ID: {task.id}
  Title: {task.title}
  Status: Complete"""
        
        return formatter.format_success(message)


class IncompleteCommand(Command):
    """
    Command to mark a task as incomplete.
    
    Usage: incomplete <id>
    """
    
    def validate_args(self, args: list[str]) -> None:
        """
        Validate incomplete command arguments.
        
        Args:
            args: Command arguments [id]
        
        Raises:
            ValueError: If arguments are invalid
        """
        if len(args) < 1:
            raise ValueError("Missing required argument: id")
        
        if len(args) > 1:
            raise ValueError("Too many arguments. Usage: incomplete <id>")
        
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
        Execute incomplete command.
        
        Args:
            args: Command arguments [id]
        
        Returns:
            Success message with updated status
        
        Raises:
            ValueError: If task not found
        """
        self.validate_args(args)
        
        task_id = int(args[0])
        task = self.task_store.toggle_complete(task_id, False)
        
        # Format success message
        message = f"""Task marked as incomplete
  ID: {task.id}
  Title: {task.title}
  Status: Incomplete"""
        
        return formatter.format_success(message)
