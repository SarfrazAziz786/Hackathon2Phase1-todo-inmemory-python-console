"""
Integration tests for the CLI flow.
"""
import unittest
from src.services.todo_service import TodoService


class TestCLIFlow(unittest.TestCase):
    """
    Integration tests for the CLI flow.
    These tests verify that the different components work together correctly.
    """

    def setUp(self):
        """Set up a fresh service instance for each test."""
        self.service = TodoService()

    def test_full_crud_flow(self):
        """Test a full CRUD (Create, Read, Update, Delete) flow."""
        # Create
        created_task = self.service.add_todo(
            title="Integration Test Task",
            description="A task for integration testing",
            due_date="2026-12-31",
            priority="High",
            category="Testing"
        )

        # Read
        retrieved_task = self.service.get_todo_by_id(created_task.id)
        self.assertIsNotNone(retrieved_task)
        self.assertEqual(retrieved_task.title, "Integration Test Task")
        self.assertEqual(retrieved_task.description, "A task for integration testing")
        self.assertEqual(retrieved_task.due_date, "2026-12-31")
        self.assertEqual(retrieved_task.priority, "High")
        self.assertEqual(retrieved_task.category, "Testing")
        self.assertFalse(retrieved_task.completed)

        # Update
        updated_task = self.service.update_todo(
            todo_id=created_task.id,
            title="Updated Integration Test Task",
            description="An updated task for integration testing",
            due_date="2027-01-01",
            priority="Medium",
            category="Development"
        )

        self.assertEqual(updated_task.title, "Updated Integration Test Task")
        self.assertEqual(updated_task.description, "An updated task for integration testing")
        self.assertEqual(updated_task.due_date, "2027-01-01")
        self.assertEqual(updated_task.priority, "Medium")
        self.assertEqual(updated_task.category, "Development")

        # Toggle completion
        completed_task = self.service.toggle_completion(created_task.id)
        self.assertTrue(completed_task.completed)

        # Verify the change persisted
        verified_task = self.service.get_todo_by_id(created_task.id)
        self.assertTrue(verified_task.completed)

        # Filter by completion status
        completed_tasks = self.service.filter_tasks(completion_status=True)
        self.assertIn(verified_task, completed_tasks)

        # Sort by title
        sorted_tasks = self.service.sort_tasks("title")
        self.assertGreaterEqual(len(sorted_tasks), 1)

        # Delete
        delete_success = self.service.delete_todo(created_task.id)
        self.assertTrue(delete_success)

        # Verify deletion
        deleted_task = self.service.get_todo_by_id(created_task.id)
        self.assertIsNone(deleted_task)

    def test_multiple_tasks_operations(self):
        """Test operations with multiple tasks."""
        # Create multiple tasks
        task1 = self.service.add_todo(title="Task 1", category="Category A", priority="High")
        task2 = self.service.add_todo(title="Task 2", category="Category B", priority="Medium")
        task3 = self.service.add_todo(title="Task 3", category="Category A", priority="Low")

        # Get all tasks
        all_tasks = self.service.get_all_todos()
        self.assertEqual(len(all_tasks), 3)

        # Filter by category
        category_a_tasks = self.service.filter_tasks(category="Category A")
        self.assertEqual(len(category_a_tasks), 2)

        # Filter by priority
        high_priority_tasks = self.service.filter_tasks(priority="High")
        self.assertEqual(len(high_priority_tasks), 1)

        # Sort by priority
        sorted_by_priority = self.service.sort_tasks("priority")
        # High priority should come first
        self.assertEqual(sorted_by_priority[0].priority, "High")

        # Sort by title
        sorted_by_title = self.service.sort_tasks("title")
        self.assertEqual(sorted_by_title[0].title, "Task 1")
        self.assertEqual(sorted_by_title[1].title, "Task 2")
        self.assertEqual(sorted_by_title[2].title, "Task 3")

    def test_date_validation_and_overdue_detection(self):
        """Test date validation and overdue detection."""
        # Add a task with a past due date
        past_task = self.service.add_todo(
            title="Past Due Task",
            due_date="2020-01-01",  # Past date
            priority="High",
            category="Testing"
        )

        # Mark it as incomplete
        if past_task.completed:
            self.service.toggle_completion(past_task.id)

        # Check if it's overdue
        overdue_tasks = [t for t in self.service.get_all_todos() if t.is_overdue()]
        self.assertIn(past_task, overdue_tasks)

        # Add a task with a future due date
        future_task = self.service.add_todo(
            title="Future Task",
            due_date="2030-12-31",  # Future date
            priority="Low",
            category="Testing"
        )

        # Check that it's not overdue
        all_overdue = self.service.get_overdue_todos()
        self.assertIn(past_task, all_overdue)
        self.assertNotIn(future_task, all_overdue)

    def test_error_handling_scenarios(self):
        """Test various error handling scenarios."""
        # Test updating non-existent task
        result = self.service.update_todo(
            todo_id=999999,
            title="Should not work"
        )
        self.assertIsNone(result)

        # Test deleting non-existent task
        result = self.service.delete_todo(999999)
        self.assertFalse(result)

        # Test getting non-existent task
        result = self.service.get_todo_by_id(999999)
        self.assertIsNone(result)

        # Test adding task with empty title (should raise error)
        with self.assertRaises(ValueError):
            self.service.add_todo(title="", category="Test")

        # Test adding task with empty category (should raise error)
        with self.assertRaises(ValueError):
            self.service.add_todo(title="Test Title", category="")


if __name__ == '__main__':
    unittest.main()