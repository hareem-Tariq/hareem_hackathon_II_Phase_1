# Demo & Screenshots Guide

This document provides visual documentation of the Todo Phase 1 Console Application.

## 📸 Screenshot Guidelines

For GitHub submission, consider adding the following screenshots to enhance the README:

### 1. Application Startup
```
╔════════════════════════════════════════╗
║     Todo Phase 1 Console App           ║
║     In-Memory Task Manager             ║
╚════════════════════════════════════════╝

Type 'help' for available commands.
Type 'quit' or 'exit' to close the application.

>
```

### 2. Help Command Output
```
> help

Available Commands:
  add <title> [description]         - Add a new task
  list                              - Show all tasks
  list <id>                         - Show task details
  update <id> title <new_title>     - Update task title
  update <id> description <desc>    - Update task description
  delete <id>                       - Delete a task
  complete <id>                     - Mark task as complete
  incomplete <id>                   - Mark task as incomplete
  help                              - Show this help message
  quit, exit                        - Exit the application

Examples:
  add "Buy groceries"
  add "Write report" "Complete Q4 analysis"
  list
  list 1
  update 2 title "New Title"
  complete 3
  delete 1
```

### 3. Adding Tasks
```
> add "Buy groceries"
✓ Task added successfully
  ID: 1
  Title: Buy groceries
  Description: 
  Status: Incomplete

> add "Write quarterly report" "Complete Q4 sales analysis by Friday EOD"
✓ Task added successfully
  ID: 2
  Title: Write quarterly report
  Description: Complete Q4 sales analysis by Friday EOD
  Status: Incomplete
```

### 4. Listing Tasks
```
> list
Tasks:
  [1] [ ] Buy groceries
  [2] [ ] Write quarterly report
  [3] [✓] Call dentist for appointment
  [4] [ ] Review project proposal

Total: 4 tasks
```

### 5. Task Details
```
> list 2
Task Details:
  ID: 2
  Title: Write quarterly report
  Description: Complete Q4 sales analysis by Friday EOD
  Status: Incomplete
```

### 6. Updating Tasks
```
> update 1 title "Buy groceries and cook dinner"
✓ Task updated successfully
  ID: 1
  Title: Buy groceries and cook dinner
  Description: 
  Status: Incomplete

> update 2 description "Q4 sales analysis - include regional breakdowns and projections"
✓ Task updated successfully
  ID: 2
  Title: Write quarterly report
  Description: Q4 sales analysis - include regional breakdowns and projections
  Status: Incomplete
```

### 7. Completing Tasks
```
> complete 1
✓ Task marked as complete
  ID: 1
  Title: Buy groceries and cook dinner

> list
Tasks:
  [1] [✓] Buy groceries and cook dinner
  [2] [ ] Write quarterly report
  [3] [✓] Call dentist for appointment
  [4] [ ] Review project proposal

Total: 4 tasks
```

### 8. Deleting Tasks
```
> delete 4
✓ Task deleted successfully
  ID: 4 removed

> list
Tasks:
  [1] [✓] Buy groceries and cook dinner
  [2] [ ] Write quarterly report
  [3] [✓] Call dentist for appointment

Total: 3 tasks
```

### 9. Error Handling Examples
```
> list 999
✗ Error: Task with ID 999 not found

> update 1 invalid "Some value"
✗ Error: Invalid update field. Use 'title' or 'description'

> add
✗ Error: Missing required argument: title

> delete abc
✗ Error: Invalid task ID. Must be a number
```

---

## 🎥 Demo Workflow

### Complete User Session Example

```
> add "Morning standup meeting"
✓ Task added successfully
  ID: 1

> add "Code review for PR #123" "Review authentication module changes"
✓ Task added successfully
  ID: 2

> add "Update documentation"
✓ Task added successfully
  ID: 3

> list
Tasks:
  [1] [ ] Morning standup meeting
  [2] [ ] Code review for PR #123
  [3] [ ] Update documentation

Total: 3 tasks

> complete 1
✓ Task marked as complete
  ID: 1

> update 3 description "Update README and API documentation"
✓ Task updated successfully
  ID: 3

> list
Tasks:
  [1] [✓] Morning standup meeting
  [2] [ ] Code review for PR #123
  [3] [ ] Update documentation

Total: 3 tasks

> list 2
Task Details:
  ID: 2
  Title: Code review for PR #123
  Description: Review authentication module changes
  Status: Incomplete

> complete 2
✓ Task marked as complete
  ID: 2

> help
[... help output ...]

> quit
Goodbye!
```

---

## 📹 Recording a Demo Video (Optional)

If creating a video demonstration:

### Recommended Flow (2-3 minutes)

1. **Introduction** (15 sec)
   - Show project structure
   - Open terminal

2. **Launch Application** (10 sec)
   - Run `.\run.ps1`
   - Show welcome screen

3. **Basic Operations** (60 sec)
   - Add 3-4 tasks
   - List tasks
   - Show task details
   - Update a task
   - Complete tasks

4. **Advanced Features** (30 sec)
   - Error handling examples
   - Help command
   - Edge cases

5. **Testing** (30 sec)
   - Run test suite
   - Show all tests passing

6. **Documentation** (15 sec)
   - Briefly show README
   - Show USAGE guide

### Tools for Recording
- **Windows**: Xbox Game Bar (Win + G), OBS Studio
- **Mac**: QuickTime, Screen Studio
- **Linux**: SimpleScreenRecorder, OBS Studio

### Video Format
- **Resolution**: 1920x1080 (1080p)
- **Frame Rate**: 30 fps
- **Format**: MP4 (H.264)
- **Duration**: 2-3 minutes
- **Audio**: Optional narration

---

## 📊 Architecture Diagram

```
┌─────────────────────────────────────────────────┐
│                                                 │
│              USER INTERFACE LAYER               │
│                                                 │
│  ┌───────────┐         ┌──────────────┐        │
│  │    CLI    │────────▶│   Formatter  │        │
│  │   Input   │◀────────│   (Output)   │        │
│  └─────┬─────┘         └──────────────┘        │
│        │                                        │
└────────┼────────────────────────────────────────┘
         │
         ▼
┌────────┴────────────────────────────────────────┐
│                                                 │
│             PARSING & VALIDATION                │
│                                                 │
│          ┌─────────────────────┐                │
│          │  Command Parser     │                │
│          │  - Tokenization     │                │
│          │  - Validation       │                │
│          │  - Routing          │                │
│          └──────────┬──────────┘                │
│                     │                           │
└─────────────────────┼───────────────────────────┘
                      │
                      ▼
┌─────────────────────┴───────────────────────────┐
│                                                 │
│            BUSINESS LOGIC LAYER                 │
│                                                 │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐     │
│  │   Add    │  │   List   │  │  Update  │     │
│  │ Command  │  │ Command  │  │ Command  │     │
│  └────┬─────┘  └────┬─────┘  └────┬─────┘     │
│       │             │             │            │
│  ┌────┴─────┐  ┌────┴─────┐  ┌────┴─────┐     │
│  │  Delete  │  │ Complete │  │   Help   │     │
│  │ Command  │  │ Command  │  │ Command  │     │
│  └────┬─────┘  └────┬─────┘  └────┬─────┘     │
│       │             │             │            │
└───────┼─────────────┼─────────────┼────────────┘
        │             │             │
        └─────────────┴─────────────┘
                      │
                      ▼
┌─────────────────────┴───────────────────────────┐
│                                                 │
│              DATA ACCESS LAYER                  │
│                                                 │
│          ┌─────────────────────┐                │
│          │    Task Store       │                │
│          │  - In-Memory Dict   │                │
│          │  - CRUD Operations  │                │
│          │  - ID Management    │                │
│          └──────────┬──────────┘                │
│                     │                           │
└─────────────────────┼───────────────────────────┘
                      │
                      ▼
┌─────────────────────┴───────────────────────────┐
│                                                 │
│              DOMAIN MODEL LAYER                 │
│                                                 │
│          ┌─────────────────────┐                │
│          │       Task          │                │
│          │  - id: int          │                │
│          │  - title: str       │                │
│          │  - description: str │                │
│          │  - completed: bool  │                │
│          └─────────────────────┘                │
│                                                 │
└─────────────────────────────────────────────────┘
```

---

## 🎨 Creating Screenshots

### Using PowerShell for Clean Output

```powershell
# Start the application
.\run.ps1

# Copy/paste commands one at a time for clean screenshots
# Use Snipping Tool or Snip & Sketch to capture terminal
```

### Recommended Screenshot Tool (Windows)
- **Snip & Sketch**: Win + Shift + S
- **Snipping Tool**: Search in Start Menu
- **PowerToys** Screen Ruler for precise cropping

### Tips for Great Screenshots
1. Use maximum terminal width for full commands
2. Clear terminal between different demos (Ctrl+L)
3. Use consistent terminal color scheme
4. Capture both command and output together
5. Save as PNG for best quality

---

## 📱 Social Media Preview

### One-Liner Description
"Clean, spec-driven CLI todo app in Python. Zero dependencies, 100% test coverage, built with Claude Code."

### Tweet/Post Template
```
🎯 Just completed Phase 1 of Hackathon II!

Built a CLI todo app with:
✅ Spec-driven development
✅ 100% test coverage
✅ Zero dependencies
✅ Clean architecture
✅ Full documentation

Tools: Python 3.13 + Claude Code + Spec-Kit Plus

#Python #CLI #SpecDriven #Hackathon

[Repository Link]
```

---

## 🔗 README Badge Suggestions

Add these visual elements to make the README more appealing:

```markdown
![Python Version](https://img.shields.io/badge/python-3.13%2B-blue.svg)
![Code Style](https://img.shields.io/badge/code%20style-PEP%208-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Tests](https://img.shields.io/badge/tests-passing-brightgreen.svg)
![Coverage](https://img.shields.io/badge/coverage-100%25-brightgreen.svg)
![Development](https://img.shields.io/badge/development-spec--driven-purple.svg)
```

---

This demo guide provides everything needed to showcase the application professionally on GitHub!
