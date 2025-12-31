# Todo Phase 1 Console Application

[![Python Version](https://img.shields.io/badge/python-3.13%2B-blue.svg)](https://www.python.org/downloads/)
[![Code Style](https://img.shields.io/badge/code%20style-PEP%208-green.svg)](https://www.python.org/dev/peps/pep-0008/)
[![Development Method](https://img.shields.io/badge/development-spec--driven-purple.svg)](speckit.constitution)

A command-line todo list application that runs entirely in memory. Built as part of **Hackathon II Phase 1** using **strict Spec-Driven Development** with Claude Code and Spec-Kit Plus.

## 🎯 Project Overview

This is a foundational todo application demonstrating clean Python architecture, test-driven development, and spec-driven design principles. All data is stored in memory with no external dependencies beyond Python's standard library.

## ✨ Features

- ✅ Add tasks with title and optional description
- ✅ View all tasks or individual task details
- ✅ Update task title or description
- ✅ Delete tasks
- ✅ Mark tasks as complete or incomplete
- ✅ In-memory storage (data lost on exit)
- ✅ Clean CLI interface

## Requirements

- Python 3.13+
- UV package manager

## Installation

1. Navigate to the project directory:
```bash
cd todo-phase1-console
```

2. No additional dependencies needed - uses Python standard library only

## Running the Application

**Recommended Method** (sets PYTHONPATH automatically):
```powershell
# Windows PowerShell
.\run.ps1
```

Or manually with Python:
```powershell
# Windows PowerShell
$env:PYTHONPATH = $PWD
python src/main.py
```

Or using the root entry point:
```powershell
# Windows PowerShell
$env:PYTHONPATH = $PWD
python main.py
```

On Linux/Mac:
```bash
PYTHONPATH=. python src/main.py
```

## Usage

### Available Commands

- `add <title> [description]` - Add a new task
- `list` - Show all tasks
- `list <id>` - Show specific task details
- `update <id> title <new_title>` - Update task title
- `update <id> description <new_desc>` - Update task description
- `delete <id>` - Delete a task
- `complete <id>` - Mark task as complete
- `incomplete <id>` - Mark task as incomplete
- `help` - Show available commands
- `quit` or `exit` - Exit the application

### Examples

```bash
# Add a task with title only
> add "Buy groceries"

# Add a task with title and description
> add "Write report" "Complete quarterly sales report by Friday"

# List all tasks
> list

# View specific task details
> list 2

# Update task title
> update 1 title "Buy groceries and cook dinner"

# Update task description
> update 2 description "Q4 sales report - include regional breakdowns"

# Mark task as complete
> complete 3

# Mark task as incomplete
> incomplete 3

# Delete a task
> delete 1
```

## Task Fields

Each task has the following fields:
- **ID**: Unique identifier (auto-generated)
- **Title**: Task name (required, max 200 characters)
- **Description**: Optional details (max 1000 characters)
- **Completed**: Boolean status (default: false)

## Limitations

- **No Persistence**: All data is stored in memory only and is lost when the application exits
- **Single User**: Designed for single-user, local use
- **No Advanced Features**: No search, filtering, tags, priorities, or due dates in Phase 1

## Testing

Run all tests:
```powershell
# Windows PowerShell
.\test.ps1
```

Or manually:
```powershell
# Windows PowerShell
$env:PYTHONPATH = $PWD
python -m unittest discover tests -v
```

Run specific test files:
```powershell
$env:PYTHONPATH = $PWD
python -m unittest tests.test_task
python -m unittest tests.test_task_store
python -m unittest tests.test_commands
python -m unittest tests.test_parser
```

On Linux/Mac:
```bash
PYTHONPATH=. python -m unittest discover tests -v
```

## Project Structure

```
todo-phase1-console/
├── src/
│   ├── models/          # Data models
│   │   └── task.py      # Task entity
│   ├── storage/         # Data storage
│   │   └── task_store.py # In-memory store
│   ├── commands/        # Command implementations
│   │   ├── base.py      # Command interface
│   │   ├── add.py       # Add task
│   │   ├── list.py      # List tasks
│   │   ├── update.py    # Update task
│   │   ├── delete.py    # Delete task
│   │   ├── complete.py  # Toggle completion
│   │   └── help.py      # Help command
│   ├── parsers/         # Input parsing
│   │   └── command_parser.py
│   ├── ui/              # User interface
│   │   └── formatter.py # Output formatting
│   └── main.py          # Main entry point
├── tests/               # Test suite
├── main.py              # Root entry point
├── pyproject.toml       # Project configuration
└── README.md            # This file
```

## 🏗️ Development Methodology

This project was built using **Strict Spec-Driven Development** with:

- **Spec-Kit Plus**: Structured specification and planning framework
- **Claude Code**: AI-assisted development following specifications
- **Test-Driven Design**: All features have corresponding test cases

### Spec-Kit Documents

- [`speckit.constitution`](speckit.constitution) - Core project principles and constraints
- [`speckit.specify`](speckit.specify) - Detailed functional specifications
- [`speckit.plan`](speckit.plan) - Architectural design and module structure
- [`speckit.tasks`](speckit.tasks) - Implementation task breakdown

## 🧪 Test Coverage

The project includes comprehensive unit tests for all components:

- **Task Model**: Entity validation and business logic
- **Task Store**: In-memory storage operations
- **Commands**: All CRUD operations and edge cases
- **Parser**: Command parsing and validation
- **Integration**: End-to-end command execution

Test coverage includes:
- ✅ Happy path scenarios
- ✅ Edge cases and validation
- ✅ Error handling
- ✅ State management

## 📋 Architecture

Clean architecture with clear separation of concerns:

```
┌─────────────┐
│     CLI     │  User Interface Layer
└──────┬──────┘
       │
┌──────▼──────┐
│   Parser    │  Command Parsing
└──────┬──────┘
       │
┌──────▼──────┐
│  Commands   │  Business Logic
└──────┬──────┘
       │
┌──────▼──────┐
│   Storage   │  Data Layer
└──────┬──────┘
       │
┌──────▼──────┐
│   Models    │  Domain Entities
└─────────────┘
```

## 🤝 Contributing

This is a hackathon educational project. For guidelines on contributing:
- Follow the principles in [`speckit.constitution`](speckit.constitution)
- Maintain test coverage for all features
- Adhere to PEP 8 style guidelines
- Use type hints and docstrings

See [CONTRIBUTING.md](CONTRIBUTING.md) for detailed guidelines.

## 📝 License

MIT License - see [LICENSE](LICENSE) file for details.

This project was created as part of Hackathon II Phase 1, demonstrating spec-driven development practices.

## 🙏 Acknowledgments

- Built with **Claude Code** (Claude Sonnet 4.5)
- Structured using **Spec-Kit Plus** methodology
- Part of **Hackathon II** learning initiative

---

**Phase**: 1 of 3 | **Status**: ✅ Complete | **Next**: Phase 2 - File Persistence
