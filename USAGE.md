# Todo Console App - User Guide

## Getting Started

### Starting the Application

**Windows (PowerShell):**
```powershell
.\run.ps1
```

Or:
```powershell
$env:PYTHONPATH = $PWD
python src/main.py
```

**Linux/Mac:**
```bash
PYTHONPATH=. python src/main.py
```

You'll see the welcome screen:
```
╔════════════════════════════════════════╗
║     Todo Phase 1 Console App           ║
║     In-Memory Task Manager             ║
╚════════════════════════════════════════╝

Type 'help' for available commands.
Type 'quit' or 'exit' to close the application.

>
```

---

## Basic Commands

### 1. Adding Tasks

**Add a task with just a title:**
```
> add "Buy groceries"
✓ Task added successfully
  ID: 1
  Title: Buy groceries
  Description: 
  Status: Incomplete
```

**Add a task with title and description:**
```
> add "Write report" "Complete quarterly sales analysis by Friday"
✓ Task added successfully
  ID: 2
  Title: Write report
  Description: Complete quarterly sales analysis by Friday
  Status: Incomplete
```

**Tips:**
- Use quotes around your title and description
- Title is required (max 200 characters)
- Description is optional (max 1000 characters)

---

### 2. Viewing Tasks

**List all tasks:**
```
> list
Tasks:
  [1] [ ] Buy groceries
  [2] [ ] Write report
  [3] [✓] Call dentist
```

**View a specific task's details:**
```
> list 2
Task Details:
  ID: 2
  Title: Write report
  Description: Complete quarterly sales analysis by Friday
  Status: Incomplete
```

**Legend:**
- `[ ]` = Incomplete task
- `[✓]` = Completed task

---

### 3. Updating Tasks

**Update a task's title:**
```
> update 1 title "Buy groceries and cook dinner"
✓ Task updated successfully
  ID: 1
  Title: Buy groceries and cook dinner
  Description: 
  Status: Incomplete
```

**Update a task's description:**
```
> update 2 description "Q4 sales report - include regional breakdowns and projections"
✓ Task updated successfully
  ID: 2
  Title: Write report
  Description: Q4 sales report - include regional breakdowns and projections
  Status: Incomplete
```

**Tips:**
- You need the task ID (shown when listing tasks)
- Specify either "title" or "description"
- New value must be in quotes

---

### 4. Completing Tasks

**Mark a task as complete:**
```
> complete 3
✓ Task marked as complete
  ID: 3
  Title: Call dentist
  Status: Complete
```

**Mark a task as incomplete:**
```
> incomplete 3
✓ Task marked as incomplete
  ID: 3
  Title: Call dentist
  Status: Incomplete
```

**Tips:**
- You can toggle tasks between complete and incomplete as many times as needed
- Completed tasks show with [✓] when you list them

---

### 5. Deleting Tasks

**Delete a task:**
```
> delete 1
✓ Task deleted successfully
  ID: 1
  Title: Buy groceries
```

**Warning:**
- Deleted tasks are permanently removed
- Task IDs are never reused, even after deletion
- There is no undo feature

---

## Complete Workflow Example

Here's a typical workflow demonstrating all features:

```
> add "Buy milk"
✓ Task added successfully
  ID: 1
  Title: Buy milk
  Description: 
  Status: Incomplete

> add "Finish project" "Complete the Phase 1 implementation"
✓ Task added successfully
  ID: 2
  Title: Finish project
  Description: Complete the Phase 1 implementation
  Status: Incomplete

> add "Call mom"
✓ Task added successfully
  ID: 3
  Title: Call mom
  Description: 
  Status: Incomplete

> list
Tasks:
  [1] [ ] Buy milk
  [2] [ ] Finish project
  [3] [ ] Call mom

> complete 1
✓ Task marked as complete
  ID: 1
  Title: Buy milk
  Status: Complete

> update 3 title "Call mom for her birthday"
✓ Task updated successfully
  ID: 3
  Title: Call mom for her birthday
  Description: 
  Status: Incomplete

> list
Tasks:
  [1] [✓] Buy milk
  [2] [ ] Finish project
  [3] [ ] Call mom for her birthday

> list 2
Task Details:
  ID: 2
  Title: Finish project
  Description: Complete the Phase 1 implementation
  Status: Incomplete

> complete 3
✓ Task marked as complete
  ID: 3
  Title: Call mom for her birthday
  Status: Complete

> delete 1
✓ Task deleted successfully
  ID: 1
  Title: Buy milk

> list
Tasks:
  [2] [ ] Finish project
  [3] [✓] Call mom for her birthday

> quit
Goodbye! Your tasks were stored in memory only and are now cleared.
```

---

## Getting Help

**Show available commands:**
```
> help

Available Commands:
  add <title> [description]           Add a new task
  list                                Show all tasks
  list <id>                           Show specific task details
  update <id> title <new_title>       Update task title
  update <id> description <new_desc>  Update task description
  delete <id>                         Delete a task
  complete <id>                       Mark task as complete
  incomplete <id>                     Mark task as incomplete
  help                                Show this help message
  quit / exit                         Exit the application
```

---

## Common Errors and Solutions

### "Title cannot be empty"
**Problem:** You tried to add or update a task with an empty title.
**Solution:** Provide a non-empty title in quotes.
```
❌ add ""
✓ add "Valid title"
```

### "Task with ID X not found"
**Problem:** You're trying to access a task that doesn't exist.
**Solution:** Use `list` to see valid task IDs.
```
> list
Tasks:
  [2] [ ] My task
> delete 1
✗ Error: Task with ID 1 not found
> delete 2
✓ Task deleted successfully
```

### "Invalid command 'xyz'"
**Problem:** You typed a command that doesn't exist.
**Solution:** Type `help` to see all available commands.

### "Task ID must be a positive integer"
**Problem:** You provided an invalid ID (like text or negative number).
**Solution:** Use only positive numbers for task IDs.
```
❌ complete abc
❌ complete -5
✓ complete 3
```

### "Title exceeds maximum length of 200 characters"
**Problem:** Your title is too long.
**Solution:** Shorten the title or move extra details to the description.

### "Description exceeds maximum length of 1000 characters"
**Problem:** Your description is too long.
**Solution:** Shorten the description.

---

## Important Notes

### In-Memory Storage
⚠️ **Your tasks are NOT saved to disk!**
- All tasks exist only in memory while the app is running
- When you quit or exit, all tasks are permanently lost
- This is by design for Phase 1
- Always finish your tasks before closing the app, or they'll be gone!

### Task IDs
- Task IDs start at 1 and increment with each new task
- IDs are never reused, even after deletion
- If you delete task 2, the next task will still be task 4 (not task 2)

### Command Syntax
- Commands are case-insensitive (`LIST` = `list` = `LiSt`)
- Always use quotes around text with spaces
- Use double quotes (") for text arguments

---

## Keyboard Shortcuts

- **Ctrl+C**: Interrupts input (shows hint to use 'quit' or 'exit')
- **Up/Down arrows**: Navigate command history (if supported by your terminal)
- **Tab**: Not supported for autocomplete

---

## Exiting the Application

**To exit:**
```
> quit
```

Or:
```
> exit
```

You'll see:
```
Goodbye! Your tasks were stored in memory only and are now cleared.
```

⚠️ Remember: All your tasks will be lost when you exit!

---

## Quick Reference Card

| Command | Example | What it does |
|---------|---------|--------------|
| `add` | `add "Task title"` | Add new task |
| `add` | `add "Title" "Description"` | Add task with description |
| `list` | `list` | Show all tasks |
| `list` | `list 5` | Show task #5 details |
| `update` | `update 3 title "New title"` | Change task title |
| `update` | `update 3 description "New desc"` | Change task description |
| `complete` | `complete 2` | Mark task as done |
| `incomplete` | `incomplete 2` | Mark task as not done |
| `delete` | `delete 4` | Remove task permanently |
| `help` | `help` | Show command list |
| `quit` | `quit` or `exit` | Close the app |

---

## Need More Help?

- Type `help` in the app for command reference
- Check the README.md file for installation and technical details
- Review the specification files for detailed behavior
