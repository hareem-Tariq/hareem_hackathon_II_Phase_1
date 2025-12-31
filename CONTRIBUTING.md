# Contributing to Todo Phase 1 Console Application

Thank you for your interest in contributing to this project! This application was built as part of Hackathon II Phase 1 using strict spec-driven development practices.

## Development Principles

This project follows the principles outlined in [`speckit.constitution`](speckit.constitution):

### 1. **Simplicity First**
- CLI-only interface
- In-memory data storage only
- No external dependencies beyond Python standard library
- No database or file persistence in Phase 1

### 2. **Clean Python Structure**
- Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/) style guidelines
- Clear separation of concerns
- Modular design with focused functions
- Type hints for all function signatures
- Comprehensive docstrings for all public APIs

### 3. **Test-Driven Development**
- All features must have corresponding unit tests
- Tests should cover happy paths and edge cases
- Maintain existing test coverage (aim for 100%)
- Run tests before submitting changes

## Getting Started

### Prerequisites

- Python 3.13 or higher
- Basic understanding of command-line applications
- Familiarity with Python standard library

### Setting Up Development Environment

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd todo-phase1-console
   ```

2. **No dependencies to install**
   This project uses only Python's standard library.

3. **Verify your setup**
   ```powershell
   # Windows PowerShell
   .\test.ps1
   ```
   
   ```bash
   # Linux/Mac
   PYTHONPATH=. python -m unittest discover tests -v
   ```

## Making Changes

### Code Style

- **Follow PEP 8**: Use consistent naming, spacing, and structure
- **Type Hints**: Add type hints to all function parameters and return values
- **Docstrings**: Use Google-style docstrings for all classes and public methods
- **Naming Conventions**:
  - Classes: `PascalCase`
  - Functions/Methods: `snake_case`
  - Constants: `UPPER_SNAKE_CASE`

### Example Code Style

```python
from typing import Optional

class TaskStore:
    """In-memory storage for tasks.
    
    Manages task creation, retrieval, updates, and deletion
    in a dictionary-based in-memory store.
    """
    
    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        """Add a new task to the store.
        
        Args:
            title: The task title (required, max 200 characters)
            description: Optional task description (max 1000 characters)
            
        Returns:
            The newly created Task object
            
        Raises:
            ValueError: If title is empty or exceeds length limits
        """
        # Implementation here
        pass
```

### Testing Requirements

All contributions must include tests:

```python
import unittest
from src.models.task import Task

class TestTask(unittest.TestCase):
    """Test suite for Task model."""
    
    def test_create_task_with_valid_title(self):
        """Test that a task can be created with a valid title."""
        task = Task(1, "Buy groceries")
        self.assertEqual(task.title, "Buy groceries")
        self.assertFalse(task.completed)
```

### Running Tests

**Windows PowerShell:**
```powershell
.\test.ps1
```

**Linux/Mac:**
```bash
PYTHONPATH=. python -m unittest discover tests -v
```

**Run specific tests:**
```bash
PYTHONPATH=. python -m unittest tests.test_task -v
```

## Project Structure

Understanding the architecture:

```
todo-phase1-console/
├── src/
│   ├── models/          # Domain entities (Task)
│   ├── storage/         # Data layer (TaskStore)
│   ├── commands/        # Business logic (Command pattern)
│   ├── parsers/         # Input parsing and validation
│   ├── ui/              # Output formatting
│   └── main.py          # Application entry point
├── tests/               # Unit tests mirroring src/ structure
├── speckit.*            # Specification documents
└── README.md            # Project overview
```

## Spec-Driven Development

This project uses Spec-Kit Plus methodology:

1. **Review Specifications**: Check [`speckit.specify`](speckit.specify) for feature requirements
2. **Follow Architecture**: Reference [`speckit.plan`](speckit.plan) for design decisions
3. **Respect Constraints**: Adhere to [`speckit.constitution`](speckit.constitution) principles
4. **Track Tasks**: Update [`speckit.tasks`](speckit.tasks) for implementation progress

## Submitting Changes

### Before Submitting

- [ ] Code follows PEP 8 style guidelines
- [ ] All new features have unit tests
- [ ] All existing tests pass
- [ ] Type hints are present on all functions
- [ ] Docstrings are complete and accurate
- [ ] No external dependencies added
- [ ] Changes align with project specifications

### Commit Message Format

Use clear, descriptive commit messages:

```
feat: Add support for task priority levels
fix: Correct task ID validation in delete command
docs: Update README with new examples
test: Add edge case tests for empty descriptions
refactor: Simplify command parser logic
```

Prefixes:
- `feat:` - New feature
- `fix:` - Bug fix
- `docs:` - Documentation changes
- `test:` - Test additions or modifications
- `refactor:` - Code restructuring without behavior change
- `style:` - Code style/formatting changes

## Code Review Process

1. Ensure all tests pass
2. Verify code style compliance
3. Check for proper type hints and docstrings
4. Confirm alignment with specifications
5. Review for simplicity and maintainability

## Phase 1 Limitations

Remember that Phase 1 has specific constraints:

- ✅ **Allowed**: Standard library features, in-memory storage
- ❌ **Not Allowed**: External packages, file I/O, databases, network calls

Future phases will expand capabilities:
- **Phase 2**: File-based persistence
- **Phase 3**: Database integration and advanced features

## Questions?

- Review the [`speckit.constitution`](speckit.constitution) for core principles
- Check [`speckit.specify`](speckit.specify) for detailed requirements
- Examine existing code and tests for patterns and examples

## Recognition

Contributors to this educational project help demonstrate best practices in:
- Spec-driven development
- Clean code architecture
- Test-driven design
- Python software engineering

Thank you for contributing to this learning initiative! 🎉
