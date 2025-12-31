"""
Task T-016: Unit Tests - Task Store

Comprehensive tests for TaskStore CRUD operations.
"""

import unittest
from src.storage.task_store import TaskStore


class TestTaskStore(unittest.TestCase):
    """Test cases for TaskStore."""
    
    def setUp(self):
        """Create a fresh TaskStore for each test."""
        self.store = TaskStore()
    
    def test_add_task(self):
        """Test adding a task."""
        task = self.store.add_task("Test task", "Test description")
        
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test task")
        self.assertEqual(task.description, "Test description")
        self.assertFalse(task.completed)
    
    def test_add_task_without_description(self):
        """Test adding a task without description."""
        task = self.store.add_task("Test task")
        
        self.assertEqual(task.description, "")
    
    def test_get_task_exists(self):
        """Test getting an existing task."""
        added_task = self.store.add_task("Test task")
        retrieved_task = self.store.get_task(added_task.id)
        
        self.assertIsNotNone(retrieved_task)
        self.assertEqual(retrieved_task.id, added_task.id)
        self.assertEqual(retrieved_task.title, "Test task")
    
    def test_get_task_not_found(self):
        """Test getting a non-existent task returns None."""
        task = self.store.get_task(999)
        self.assertIsNone(task)
    
    def test_get_all_tasks_empty(self):
        """Test getting all tasks from empty store."""
        tasks = self.store.get_all_tasks()
        self.assertEqual(len(tasks), 0)
    
    def test_get_all_tasks_ordered(self):
        """Test getting all tasks returns them ordered by ID."""
        task1 = self.store.add_task("First")
        task2 = self.store.add_task("Second")
        task3 = self.store.add_task("Third")
        
        tasks = self.store.get_all_tasks()
        
        self.assertEqual(len(tasks), 3)
        self.assertEqual(tasks[0].id, task1.id)
        self.assertEqual(tasks[1].id, task2.id)
        self.assertEqual(tasks[2].id, task3.id)
    
    def test_update_task_title(self):
        """Test updating a task's title."""
        task = self.store.add_task("Original title")
        updated = self.store.update_task(task.id, title="New title")
        
        self.assertEqual(updated.title, "New title")
        self.assertEqual(updated.description, "")  # Unchanged
    
    def test_update_task_description(self):
        """Test updating a task's description."""
        task = self.store.add_task("Title", "Original description")
        updated = self.store.update_task(task.id, description="New description")
        
        self.assertEqual(updated.title, "Title")  # Unchanged
        self.assertEqual(updated.description, "New description")
    
    def test_update_task_both_fields(self):
        """Test updating both title and description."""
        task = self.store.add_task("Original", "Original desc")
        updated = self.store.update_task(task.id, title="New", description="New desc")
        
        self.assertEqual(updated.title, "New")
        self.assertEqual(updated.description, "New desc")
    
    def test_update_task_not_found(self):
        """Test updating non-existent task raises error."""
        with self.assertRaises(ValueError) as context:
            self.store.update_task(999, title="New title")
        self.assertIn("not found", str(context.exception).lower())
    
    def test_delete_task(self):
        """Test deleting a task."""
        task = self.store.add_task("Test task")
        deleted = self.store.delete_task(task.id)
        
        self.assertIsNotNone(deleted)
        self.assertEqual(deleted.id, task.id)
        
        # Verify task is actually deleted
        self.assertIsNone(self.store.get_task(task.id))
    
    def test_delete_task_not_found(self):
        """Test deleting non-existent task returns None."""
        deleted = self.store.delete_task(999)
        self.assertIsNone(deleted)
    
    def test_toggle_complete(self):
        """Test toggling task completion status."""
        task = self.store.add_task("Test task")
        
        # Mark as complete
        updated = self.store.toggle_complete(task.id, True)
        self.assertTrue(updated.completed)
        
        # Mark as incomplete
        updated = self.store.toggle_complete(task.id, False)
        self.assertFalse(updated.completed)
    
    def test_toggle_complete_not_found(self):
        """Test toggling completion on non-existent task raises error."""
        with self.assertRaises(ValueError) as context:
            self.store.toggle_complete(999, True)
        self.assertIn("not found", str(context.exception).lower())
    
    def test_id_generation_sequential(self):
        """Test IDs are generated sequentially."""
        task1 = self.store.add_task("First")
        task2 = self.store.add_task("Second")
        task3 = self.store.add_task("Third")
        
        self.assertEqual(task1.id, 1)
        self.assertEqual(task2.id, 2)
        self.assertEqual(task3.id, 3)
    
    def test_id_not_reused_after_delete(self):
        """Test deleted task IDs are not reused."""
        task1 = self.store.add_task("First")
        task2 = self.store.add_task("Second")
        
        self.store.delete_task(task1.id)
        
        task3 = self.store.add_task("Third")
        
        # task3 should get ID 3, not reuse ID 1
        self.assertEqual(task3.id, 3)


if __name__ == '__main__':
    unittest.main()
