"""
Task T-017: Unit Tests - Commands

Unit tests for all command classes.
"""

import unittest
from src.storage.task_store import TaskStore
from src.commands.add import AddCommand
from src.commands.list import ListCommand
from src.commands.update import UpdateCommand
from src.commands.delete import DeleteCommand
from src.commands.complete import CompleteCommand, IncompleteCommand
from src.commands.help import HelpCommand


class TestAddCommand(unittest.TestCase):
    """Test cases for AddCommand."""
    
    def setUp(self):
        """Create a fresh TaskStore and command for each test."""
        self.store = TaskStore()
        self.cmd = AddCommand(self.store)
    
    def test_add_with_title_only(self):
        """Test adding task with title only."""
        result = self.cmd.execute(["Buy milk"])
        self.assertIn("✓", result)
        self.assertIn("Buy milk", result)
        self.assertEqual(len(self.store.get_all_tasks()), 1)
    
    def test_add_with_title_and_description(self):
        """Test adding task with title and description."""
        result = self.cmd.execute(["Buy milk", "From the store"])
        self.assertIn("✓", result)
        self.assertIn("Buy milk", result)
        self.assertIn("From the store", result)
    
    def test_add_missing_title(self):
        """Test adding task without title raises error."""
        with self.assertRaises(ValueError):
            self.cmd.execute([])
    
    def test_add_too_many_args(self):
        """Test adding task with too many arguments raises error."""
        with self.assertRaises(ValueError):
            self.cmd.execute(["Title", "Desc", "Extra"])
    
    def test_add_empty_title(self):
        """Test adding task with empty title raises error."""
        with self.assertRaises(ValueError):
            self.cmd.execute([""])


class TestListCommand(unittest.TestCase):
    """Test cases for ListCommand."""
    
    def setUp(self):
        """Create a fresh TaskStore and command for each test."""
        self.store = TaskStore()
        self.cmd = ListCommand(self.store)
    
    def test_list_empty(self):
        """Test listing tasks when store is empty."""
        result = self.cmd.execute([])
        self.assertIn("No tasks", result)
    
    def test_list_all_tasks(self):
        """Test listing all tasks."""
        self.store.add_task("First task")
        self.store.add_task("Second task")
        
        result = self.cmd.execute([])
        self.assertIn("First task", result)
        self.assertIn("Second task", result)
        self.assertIn("[ ]", result)  # Incomplete checkbox
    
    def test_list_single_task(self):
        """Test listing single task details."""
        task = self.store.add_task("Test task", "Test description")
        
        result = self.cmd.execute([str(task.id)])
        self.assertIn("Task Details", result)
        self.assertIn("Test task", result)
        self.assertIn("Test description", result)
    
    def test_list_task_not_found(self):
        """Test listing non-existent task raises error."""
        with self.assertRaises(ValueError):
            self.cmd.execute(["999"])
    
    def test_list_invalid_id(self):
        """Test listing with invalid ID raises error."""
        with self.assertRaises(ValueError):
            self.cmd.execute(["abc"])


class TestUpdateCommand(unittest.TestCase):
    """Test cases for UpdateCommand."""
    
    def setUp(self):
        """Create a fresh TaskStore and command for each test."""
        self.store = TaskStore()
        self.cmd = UpdateCommand(self.store)
    
    def test_update_title(self):
        """Test updating task title."""
        task = self.store.add_task("Old title")
        
        result = self.cmd.execute([str(task.id), "title", "New title"])
        self.assertIn("✓", result)
        self.assertIn("New title", result)
        
        updated = self.store.get_task(task.id)
        self.assertEqual(updated.title, "New title")
    
    def test_update_description(self):
        """Test updating task description."""
        task = self.store.add_task("Title", "Old description")
        
        result = self.cmd.execute([str(task.id), "description", "New description"])
        self.assertIn("✓", result)
        self.assertIn("New description", result)
        
        updated = self.store.get_task(task.id)
        self.assertEqual(updated.description, "New description")
    
    def test_update_task_not_found(self):
        """Test updating non-existent task raises error."""
        with self.assertRaises(ValueError):
            self.cmd.execute(["999", "title", "New title"])
    
    def test_update_invalid_field(self):
        """Test updating with invalid field name raises error."""
        task = self.store.add_task("Title")
        with self.assertRaises(ValueError):
            self.cmd.execute([str(task.id), "invalid", "value"])
    
    def test_update_missing_args(self):
        """Test updating with missing arguments raises error."""
        with self.assertRaises(ValueError):
            self.cmd.execute(["1", "title"])


class TestDeleteCommand(unittest.TestCase):
    """Test cases for DeleteCommand."""
    
    def setUp(self):
        """Create a fresh TaskStore and command for each test."""
        self.store = TaskStore()
        self.cmd = DeleteCommand(self.store)
    
    def test_delete_existing_task(self):
        """Test deleting an existing task."""
        task = self.store.add_task("Test task")
        
        result = self.cmd.execute([str(task.id)])
        self.assertIn("✓", result)
        self.assertIn("deleted", result.lower())
        
        # Verify task is deleted
        self.assertIsNone(self.store.get_task(task.id))
    
    def test_delete_task_not_found(self):
        """Test deleting non-existent task raises error."""
        with self.assertRaises(ValueError):
            self.cmd.execute(["999"])
    
    def test_delete_missing_id(self):
        """Test deleting without ID raises error."""
        with self.assertRaises(ValueError):
            self.cmd.execute([])
    
    def test_delete_invalid_id(self):
        """Test deleting with invalid ID raises error."""
        with self.assertRaises(ValueError):
            self.cmd.execute(["abc"])


class TestCompleteCommands(unittest.TestCase):
    """Test cases for CompleteCommand and IncompleteCommand."""
    
    def setUp(self):
        """Create a fresh TaskStore and commands for each test."""
        self.store = TaskStore()
        self.complete_cmd = CompleteCommand(self.store)
        self.incomplete_cmd = IncompleteCommand(self.store)
    
    def test_mark_complete(self):
        """Test marking task as complete."""
        task = self.store.add_task("Test task")
        
        result = self.complete_cmd.execute([str(task.id)])
        self.assertIn("✓", result)
        self.assertIn("complete", result.lower())
        
        updated = self.store.get_task(task.id)
        self.assertTrue(updated.completed)
    
    def test_mark_incomplete(self):
        """Test marking task as incomplete."""
        task = self.store.add_task("Test task")
        self.store.toggle_complete(task.id, True)
        
        result = self.incomplete_cmd.execute([str(task.id)])
        self.assertIn("✓", result)
        self.assertIn("incomplete", result.lower())
        
        updated = self.store.get_task(task.id)
        self.assertFalse(updated.completed)
    
    def test_complete_task_not_found(self):
        """Test completing non-existent task raises error."""
        with self.assertRaises(ValueError):
            self.complete_cmd.execute(["999"])
    
    def test_incomplete_task_not_found(self):
        """Test marking non-existent task incomplete raises error."""
        with self.assertRaises(ValueError):
            self.incomplete_cmd.execute(["999"])


class TestHelpCommand(unittest.TestCase):
    """Test cases for HelpCommand."""
    
    def setUp(self):
        """Create a fresh TaskStore and command for each test."""
        self.store = TaskStore()
        self.cmd = HelpCommand(self.store)
    
    def test_help_displays_commands(self):
        """Test help command displays available commands."""
        result = self.cmd.execute([])
        
        self.assertIn("add", result.lower())
        self.assertIn("list", result.lower())
        self.assertIn("update", result.lower())
        self.assertIn("delete", result.lower())
        self.assertIn("complete", result.lower())
    
    def test_help_with_args_raises_error(self):
        """Test help command with arguments raises error."""
        with self.assertRaises(ValueError):
            self.cmd.execute(["something"])


if __name__ == '__main__':
    unittest.main()
