"""
Task T-015: Unit Tests - Task Model

Comprehensive tests for Task class validation and behavior.
"""

import unittest
from src.models.task import Task


class TestTask(unittest.TestCase):
    """Test cases for Task model."""
    
    def test_create_valid_task(self):
        """Test creating a task with valid data."""
        task = Task(1, "Test task", "Test description", False)
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test task")
        self.assertEqual(task.description, "Test description")
        self.assertFalse(task.completed)
    
    def test_create_task_with_defaults(self):
        """Test creating a task with default values."""
        task = Task(1, "Test task")
        self.assertEqual(task.description, "")
        self.assertFalse(task.completed)
    
    def test_validate_title_empty(self):
        """Test validation rejects empty title."""
        with self.assertRaises(ValueError) as context:
            Task(1, "")
        self.assertIn("empty", str(context.exception).lower())
    
    def test_validate_title_whitespace_only(self):
        """Test validation rejects whitespace-only title."""
        with self.assertRaises(ValueError) as context:
            Task(1, "   ")
        self.assertIn("empty", str(context.exception).lower())
    
    def test_validate_title_too_long(self):
        """Test validation rejects title exceeding 200 characters."""
        long_title = "x" * 201
        with self.assertRaises(ValueError) as context:
            Task(1, long_title)
        self.assertIn("200", str(context.exception))
    
    def test_validate_title_max_length_accepted(self):
        """Test validation accepts title at max length."""
        max_title = "x" * 200
        task = Task(1, max_title)
        self.assertEqual(task.title, max_title)
    
    def test_validate_description_too_long(self):
        """Test validation rejects description exceeding 1000 characters."""
        long_desc = "x" * 1001
        with self.assertRaises(ValueError) as context:
            Task(1, "Valid title", long_desc)
        self.assertIn("1000", str(context.exception))
    
    def test_validate_description_max_length_accepted(self):
        """Test validation accepts description at max length."""
        max_desc = "x" * 1000
        task = Task(1, "Valid title", max_desc)
        self.assertEqual(task.description, max_desc)
    
    def test_to_dict_format(self):
        """Test to_dict returns correct structure."""
        task = Task(1, "Test task", "Test description", True)
        result = task.to_dict()
        
        self.assertEqual(result['id'], 1)
        self.assertEqual(result['title'], "Test task")
        self.assertEqual(result['description'], "Test description")
        self.assertTrue(result['completed'])
    
    def test_str_representation(self):
        """Test __str__ returns readable format."""
        task = Task(1, "Test task", "Test description", False)
        result = str(task)
        
        self.assertIn("1", result)
        self.assertIn("Test task", result)
        self.assertIn("Incomplete", result)
    
    def test_str_representation_completed(self):
        """Test __str__ shows completed status."""
        task = Task(1, "Test task", "Test description", True)
        result = str(task)
        
        self.assertIn("Complete", result)


if __name__ == '__main__':
    unittest.main()
