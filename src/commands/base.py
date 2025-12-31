"""
Task T-005: Command Base Class

Abstract base class for all command implementations.
Defines the command interface and common functionality.
"""

from abc import ABC, abstractmethod
from src.storage.task_store import TaskStore


class Command(ABC):
    """
    Abstract base class for all commands.
    
    All command implementations must inherit from this class
    and implement execute() and validate_args() methods.
    """
    
    def __init__(self, task_store: TaskStore):
        """
        Initialize command with task store reference.
        
        Args:
            task_store: TaskStore instance for data operations
        """
        self.task_store = task_store
    
    @abstractmethod
    def execute(self, args: list[str]) -> str:
        """
        Execute the command.
        
        Args:
            args: Command arguments
        
        Returns:
            Result message to display
        
        Raises:
            ValueError: If execution fails due to invalid data
        """
        pass
    
    @abstractmethod
    def validate_args(self, args: list[str]) -> None:
        """
        Validate command arguments.
        
        Args:
            args: Command arguments to validate
        
        Raises:
            ValueError: If arguments are invalid
        """
        pass
