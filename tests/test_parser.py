"""
Task T-018: Integration Tests

Integration tests for full command workflows.
Tests complete user scenarios end-to-end.
"""

import unittest
from src.storage.task_store import TaskStore
from src.parsers.command_parser import CommandParser


class TestIntegration(unittest.TestCase):
    """Integration test cases for complete workflows."""
    
    def setUp(self):
        """Create a fresh TaskStore and parser for each test."""
        self.store = TaskStore()
        self.parser = CommandParser(self.store)
    
    def test_add_and_list_tasks(self):
        """Test adding multiple tasks and listing them."""
        # Add tasks
        cmd1, args1 = self.parser.parse('add "First task"')
        result1 = cmd1.execute(args1)
        self.assertIn("✓", result1)
        
        cmd2, args2 = self.parser.parse('add "Second task" "With description"')
        result2 = cmd2.execute(args2)
        self.assertIn("✓", result2)
        
        # List all tasks
        cmd3, args3 = self.parser.parse('list')
        result3 = cmd3.execute(args3)
        
        self.assertIn("First task", result3)
        self.assertIn("Second task", result3)
        self.assertIn("[ ]", result3)  # Both incomplete
    
    def test_add_update_and_view(self):
        """Test adding task, updating it, and viewing details."""
        # Add task
        cmd1, args1 = self.parser.parse('add "Original title" "Original description"')
        cmd1.execute(args1)
        
        # Update title
        cmd2, args2 = self.parser.parse('update 1 title "Updated title"')
        cmd2.execute(args2)
        
        # View details
        cmd3, args3 = self.parser.parse('list 1')
        result = cmd3.execute(args3)
        
        self.assertIn("Updated title", result)
        self.assertIn("Original description", result)
    
    def test_add_complete_and_list(self):
        """Test adding task, completing it, and verifying in list."""
        # Add tasks
        cmd1, args1 = self.parser.parse('add "Task 1"')
        cmd1.execute(args1)
        
        cmd2, args2 = self.parser.parse('add "Task 2"')
        cmd2.execute(args2)
        
        # Complete first task
        cmd3, args3 = self.parser.parse('complete 1')
        cmd3.execute(args3)
        
        # List all
        cmd4, args4 = self.parser.parse('list')
        result = cmd4.execute(args4)
        
        # Should have one complete, one incomplete
        self.assertIn("[✓]", result)
        self.assertIn("[ ]", result)
    
    def test_add_delete_and_verify(self):
        """Test adding tasks, deleting one, and verifying."""
        # Add tasks
        cmd1, args1 = self.parser.parse('add "Task 1"')
        cmd1.execute(args1)
        
        cmd2, args2 = self.parser.parse('add "Task 2"')
        cmd2.execute(args2)
        
        cmd3, args3 = self.parser.parse('add "Task 3"')
        cmd3.execute(args3)
        
        # Delete task 2
        cmd4, args4 = self.parser.parse('delete 2')
        cmd4.execute(args4)
        
        # List all
        cmd5, args5 = self.parser.parse('list')
        result = cmd5.execute(args5)
        
        self.assertIn("Task 1", result)
        self.assertNotIn("Task 2", result)
        self.assertIn("Task 3", result)
    
    def test_multiple_operations_sequence(self):
        """Test a complex sequence of operations."""
        # Add 3 tasks
        self.parser.parse('add "Task 1"')[0].execute(['Task 1'])
        self.parser.parse('add "Task 2" "Description 2"')[0].execute(['Task 2', 'Description 2'])
        self.parser.parse('add "Task 3"')[0].execute(['Task 3'])
        
        # Complete task 1 and 3
        self.parser.parse('complete 1')[0].execute(['1'])
        self.parser.parse('complete 3')[0].execute(['3'])
        
        # Update task 2
        self.parser.parse('update 2 title "Updated Task 2"')[0].execute(['2', 'title', 'Updated Task 2'])
        
        # Delete task 1
        self.parser.parse('delete 1')[0].execute(['1'])
        
        # List all
        cmd, args = self.parser.parse('list')
        result = cmd.execute(args)
        
        # Should have task 2 (incomplete, updated) and task 3 (complete)
        self.assertIn("Updated Task 2", result)
        self.assertIn("Task 3", result)
        self.assertNotIn("Task 1", result)
        
        # Verify count
        tasks = self.store.get_all_tasks()
        self.assertEqual(len(tasks), 2)
    
    def test_error_recovery(self):
        """Test that errors don't corrupt state."""
        # Add a task
        cmd1, args1 = self.parser.parse('add "Valid task"')
        cmd1.execute(args1)
        
        # Try invalid operations
        try:
            cmd2, args2 = self.parser.parse('delete 999')
            cmd2.execute(args2)
        except ValueError:
            pass  # Expected
        
        try:
            cmd3, args3 = self.parser.parse('update 999 title "Invalid"')
            cmd3.execute(args3)
        except ValueError:
            pass  # Expected
        
        # Verify original task still exists
        tasks = self.store.get_all_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].title, "Valid task")
    
    def test_empty_list_operations(self):
        """Test operations on empty list."""
        # List when empty
        cmd1, args1 = self.parser.parse('list')
        result = cmd1.execute(args1)
        self.assertIn("No tasks", result)
        
        # Try to delete from empty list
        with self.assertRaises(ValueError):
            cmd2, args2 = self.parser.parse('delete 1')
            cmd2.execute(args2)
    
    def test_invalid_id_operations(self):
        """Test operations with invalid IDs."""
        # Add a task
        cmd1, args1 = self.parser.parse('add "Task"')
        cmd1.execute(args1)
        
        # Try operations with invalid IDs
        with self.assertRaises(ValueError):
            cmd2, args2 = self.parser.parse('complete abc')
            cmd2.execute(args2)
        
        with self.assertRaises(ValueError):
            cmd3, args3 = self.parser.parse('delete -5')
            cmd3.execute(args3)
        
        with self.assertRaises(ValueError):
            cmd4, args4 = self.parser.parse('list xyz')
            cmd4.execute(args4)


if __name__ == '__main__':
    unittest.main()
