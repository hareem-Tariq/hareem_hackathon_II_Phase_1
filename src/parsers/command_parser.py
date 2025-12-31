"""
Task T-012: Command Parser

Parses user input and routes to appropriate command handlers.
Uses shlex for proper quote handling.
"""

import shlex
from src.storage.task_store import TaskStore
from src.commands.base import Command
from src.commands.add import AddCommand
from src.commands.list import ListCommand
from src.commands.update import UpdateCommand
from src.commands.delete import DeleteCommand
from src.commands.complete import CompleteCommand, IncompleteCommand
from src.commands.help import HelpCommand


class CommandParser:
    """
    Parses user input and creates appropriate Command objects.
    
    Maintains a registry of all available commands and handles
    tokenization of input strings with quote support.
    """
    
    def __init__(self, task_store: TaskStore):
        """
        Initialize parser with task store.
        
        Args:
            task_store: TaskStore instance for command execution
        """
        self.task_store = task_store
        self._command_registry: dict[str, Command] = {}
        self._register_commands()
    
    def _register_commands(self) -> None:
        """Register all available commands in the registry."""
        self._command_registry = {
            'add': AddCommand(self.task_store),
            'list': ListCommand(self.task_store),
            'update': UpdateCommand(self.task_store),
            'delete': DeleteCommand(self.task_store),
            'complete': CompleteCommand(self.task_store),
            'incomplete': IncompleteCommand(self.task_store),
            'help': HelpCommand(self.task_store),
        }
    
    def parse(self, input_string: str) -> tuple[Command, list[str]]:
        """
        Parse user input into command and arguments.
        
        Args:
            input_string: Raw user input
        
        Returns:
            Tuple of (Command object, arguments list)
        
        Raises:
            ValueError: If command is invalid or input malformed
        """
        tokens = self._tokenize(input_string)
        
        if not tokens:
            raise ValueError("No command entered")
        
        command_name = tokens[0].lower()
        args = tokens[1:]
        
        if command_name not in self._command_registry:
            raise ValueError(f"Invalid command '{command_name}'. Type 'help' for available commands")
        
        command = self._command_registry[command_name]
        return command, args
    
    def _tokenize(self, input_string: str) -> list[str]:
        """
        Tokenize input string, handling quoted arguments.
        
        Args:
            input_string: Raw user input
        
        Returns:
            List of tokens
        
        Raises:
            ValueError: If input format is invalid (unclosed quotes, etc.)
        """
        try:
            tokens = shlex.split(input_string)
            return [token.strip() for token in tokens]
        except ValueError as e:
            raise ValueError(f"Invalid input format: {str(e)}")
