"""
Task T-002: Task Data Model

Task entity with validation and business rules.
Implements the core data structure for todo tasks.
"""


class Task:
    """
    Represents a single todo task.
    
    Attributes:
        id (int): Unique task identifier
        title (str): Task title (max 200 characters)
        description (str): Optional task description (max 1000 characters)
        completed (bool): Completion status
    """
    
    def __init__(self, id: int, title: str, description: str = "", completed: bool = False):
        """
        Initialize a new Task.
        
        Args:
            id: Unique task identifier
            title: Task title
            description: Optional task description (default: "")
            completed: Completion status (default: False)
        
        Raises:
            ValueError: If title or description violate constraints
        """
        self.validate_title(title)
        self.validate_description(description)
        
        self.id = id
        self.title = title
        self.description = description
        self.completed = completed
    
    @staticmethod
    def validate_title(title: str) -> None:
        """
        Validate task title constraints.
        
        Args:
            title: Title to validate
        
        Raises:
            ValueError: If title is empty or exceeds 200 characters
        """
        if not title or not title.strip():
            raise ValueError("Title cannot be empty")
        if len(title) > 200:
            raise ValueError("Title exceeds maximum length of 200 characters")
    
    @staticmethod
    def validate_description(description: str) -> None:
        """
        Validate task description constraints.
        
        Args:
            description: Description to validate
        
        Raises:
            ValueError: If description exceeds 1000 characters
        """
        if len(description) > 1000:
            raise ValueError("Description exceeds maximum length of 1000 characters")
    
    def to_dict(self) -> dict:
        """
        Convert task to dictionary representation.
        
        Returns:
            Dictionary with task fields
        """
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'completed': self.completed
        }
    
    def __str__(self) -> str:
        """
        Return string representation of task.
        
        Returns:
            Readable task representation
        """
        status = "Complete" if self.completed else "Incomplete"
        return f"Task {self.id}: {self.title} [{status}]"
