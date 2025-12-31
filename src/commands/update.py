"""
Task T-008: Update Task Command

Implements command to update task title or description.
Requires task ID, field name, and new value.
"""

from src.commands.base import Command
from src.ui import formatter


class UpdateCommand(Command):
    """
    Command to update a task.
    
    Usage:
        update <id> title <new_title>
        update <id> description <new_description>
    """
    
    def validate_args(self, args: list[str]) -> None:
        """
        Validate update command arguments.
        
        Args:
            args: Command arguments [id, field, value]
        
        Raises:
            ValueError: If arguments are invalid
        """
        if len(args) < 3:
            raise ValueError("Missing arguments. Usage: update <id> title|description <value>")
        
        if len(args) > 3:
            raise ValueError("Too many arguments. Usage: update <id> title|description <value>")
        
        # Validate ID
        try:
            task_id = int(args[0])
            if task_id <= 0:
                raise ValueError("Task ID must be a positive integer")
        except ValueError as e:
            if "invalid literal" in str(e):
                raise ValueError("Task ID must be a positive integer")
            raise
        
        # Validate field name
        field = args[1].lower()
        if field not in ['title', 'description']:
            raise ValueError("Field must be 'title' or 'description'")
    
    def execute(self, args: list[str]) -> str:
        """
        Execute update command.
        
        Args:
            args: Command arguments [id, field, value]
        
        Returns:
            Success message with updated task details
        
        Raises:
            ValueError: If task not found or update fails
        """
        self.validate_args(args)
        
        task_id = int(args[0])
        field = args[1].lower()
        value = args[2]
        
        if field == 'title':
            task = self.task_store.update_task(task_id, title=value)
        else:  # description
            task = self.task_store.update_task(task_id, description=value)
        
        # Format success message with updated task details
        status = "Complete" if task.completed else "Incomplete"
        message = f"""Task updated successfully
  ID: {task.id}
  Title: {task.title}
  Description: {task.description}
  Status: {status}"""
        
        return formatter.format_success(message)
