"""
Task T-013: Main REPL Loop

Main application entry point with REPL (Read-Eval-Print Loop).
Handles user interaction, command execution, and error handling.
"""

from src.storage.task_store import TaskStore
from src.parsers.command_parser import CommandParser
from src.ui import formatter


def display_welcome() -> None:
    """Display welcome message on application start."""
    print(formatter.format_welcome())


def display_goodbye() -> None:
    """Display goodbye message on application exit."""
    print(formatter.format_goodbye())


def run_repl(parser: CommandParser) -> None:
    """
    Run the main REPL (Read-Eval-Print Loop).
    
    Args:
        parser: CommandParser instance for parsing input
    """
    while True:
        try:
            # Read user input
            user_input = input("> ").strip()
            
            # Check for empty input
            if not user_input:
                continue
            
            # Check for quit/exit commands
            if user_input.lower() in ['quit', 'exit']:
                break
            
            # Parse and execute command
            command, args = parser.parse(user_input)
            result = command.execute(args)
            
            # Print result
            print(result)
            
        except ValueError as e:
            # Handle expected errors (validation, not found, etc.)
            print(formatter.format_error(str(e)))
        
        except KeyboardInterrupt:
            # Handle Ctrl+C gracefully
            print("\nUse 'quit' or 'exit' to close the application")
        
        except Exception as e:
            # Handle unexpected errors
            print(formatter.format_error(f"Unexpected error: {str(e)}"))


def main() -> None:
    """
    Main application entry point.
    
    Initializes components and starts REPL loop.
    """
    # Initialize components
    task_store = TaskStore()
    parser = CommandParser(task_store)
    
    # Display welcome and run REPL
    display_welcome()
    run_repl(parser)
    display_goodbye()


if __name__ == "__main__":
    main()
