"""
Task T-003: Task Store (In-Memory Storage)

In-memory storage for tasks with CRUD operations.
Uses dictionary for O(1) lookups and sequential ID generation.
"""

from src.models.task import Task


class TaskStore:
    """
    In-memory storage for tasks.
    
    Manages task lifecycle with auto-incrementing IDs.
    All data is lost when application terminates (no persistence).
    """
    
    def __init__(self):
        """Initialize empty task store."""
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1
    
    def add_task(self, title: str, description: str = "") -> Task:
        """
        Create and store a new task.
        
        Args:
            title: Task title
            description: Optional task description
        
        Returns:
            Newly created Task object
        
        Raises:
            ValueError: If title or description violate constraints
        """
        task_id = self._generate_id()
        task = Task(task_id, title, description, completed=False)
        self._tasks[task_id] = task
        return task
    
    def get_task(self, task_id: int) -> Task | None:
        """
        Retrieve a task by ID.
        
        Args:
            task_id: Task identifier
        
        Returns:
            Task object if found, None otherwise
        """
        return self._tasks.get(task_id)
    
    def get_all_tasks(self) -> list[Task]:
        """
        Retrieve all tasks ordered by ID.
        
        Returns:
            List of all tasks sorted by ID
        """
        return sorted(self._tasks.values(), key=lambda t: t.id)
    
    def update_task(self, task_id: int, title: str | None = None, description: str | None = None) -> Task:
        """
        Update a task's title or description.
        
        Args:
            task_id: Task identifier
            title: New title (optional)
            description: New description (optional)
        
        Returns:
            Updated Task object
        
        Raises:
            ValueError: If task not found or new values violate constraints
        """
        task = self.get_task(task_id)
        if task is None:
            raise ValueError(f"Task with ID {task_id} not found")
        
        if title is not None:
            Task.validate_title(title)
            task.title = title
        
        if description is not None:
            Task.validate_description(description)
            task.description = description
        
        return task
    
    def delete_task(self, task_id: int) -> Task | None:
        """
        Delete a task by ID.
        
        Args:
            task_id: Task identifier
        
        Returns:
            Deleted Task object if found, None otherwise
        """
        return self._tasks.pop(task_id, None)
    
    def toggle_complete(self, task_id: int, completed: bool) -> Task:
        """
        Update task completion status.
        
        Args:
            task_id: Task identifier
            completed: New completion status
        
        Returns:
            Updated Task object
        
        Raises:
            ValueError: If task not found
        """
        task = self.get_task(task_id)
        if task is None:
            raise ValueError(f"Task with ID {task_id} not found")
        
        task.completed = completed
        return task
    
    def _generate_id(self) -> int:
        """
        Generate next unique task ID.
        
        Returns:
            Next available ID
        """
        current_id = self._next_id
        self._next_id += 1
        return current_id
