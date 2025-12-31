"""
Task T-007: List Tasks Command

Implements command to view all tasks or single task details.
Supports two modes: list all or list by ID.
"""

from src.commands.base import Command
from src.ui import formatter


class ListCommand(Command):
    """
    Command to list tasks.
    
    Usage: 
        list          - Show all tasks
        list <id>     - Show specific task details
    """
    
    def validate_args(self, args: list[str]) -> None:
        """
        Validate list command arguments.
        
        Args:
            args: Command arguments [id?]
        
        Raises:
            ValueError: If arguments are invalid
        """
        if len(args) > 1:
            raise ValueError("Too many arguments. Usage: list [id]")
        
        if len(args) == 1:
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
        Execute list command.
        
        Args:
            args: Command arguments [id?]
        
        Returns:
            Formatted task list or task details
        
        Raises:
            ValueError: If task ID not found
        """
        self.validate_args(args)
        
        if len(args) == 0:
            # List all tasks
            tasks = self.task_store.get_all_tasks()
            return formatter.format_task_list(tasks)
        else:
            # List single task details
            task_id = int(args[0])
            task = self.task_store.get_task(task_id)
            
            if task is None:
                raise ValueError(f"Task with ID {task_id} not found")
            
            return formatter.format_task_detail(task)
