"""
Task T-011: Help Command

Implements command to display available commands and usage.
No arguments required.
"""

from src.commands.base import Command
from src.ui import formatter


class HelpCommand(Command):
    """
    Command to display help information.
    
    Usage: help
    """
    
    def validate_args(self, args: list[str]) -> None:
        """
        Validate help command arguments.
        
        Args:
            args: Command arguments (should be empty)
        
        Raises:
            ValueError: If any arguments provided
        """
        if len(args) > 0:
            raise ValueError("Help command takes no arguments")
    
    def execute(self, args: list[str]) -> str:
        """
        Execute help command.
        
        Args:
            args: Command arguments (ignored)
        
        Returns:
            Help text with all available commands
        """
        self.validate_args(args)
        return formatter.format_help()
