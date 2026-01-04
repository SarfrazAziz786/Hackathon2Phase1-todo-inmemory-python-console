"""
Unit tests for the TodoService class.
"""
import unittest
from src.services.todo_service import TodoService
from src.models.todo_item import TodoItem


class TestTodoService(unittest.TestCase):
    """
    Test cases for the TodoService class.
    """

    def setUp(self):
        """Set up a fresh service instance for each test."""
        self.service = TodoService()

    def test_add_todo_basic(self):
        """Test adding a basic todo item."""
        todo = self.service.add_todo(title="Test Task", category="General")

        self.assertEqual(todo.title, "Test Task")
        self.assertEqual(todo.category, "General")
        self.assertEqual(todo.completed, False)
        self.assertEqual(todo.priority, "Medium")
        self.assertIsNotNone(todo.id)

    def test_add_todo_with_all_fields(self):
        """Test adding a todo with all enhanced fields."""
        todo = self.service.add_todo(
            title="Complete Project",
            description="Finish the project by deadline",
            due_date="2026-12-31",
            priority="High",
            category="Work"
        )

        self.assertEqual(todo.title, "Complete Project")
        self.assertEqual(todo.description, "Finish the project by deadline")
        self.assertEqual(todo.due_date, "2026-12-31")
        self.assertEqual(todo.priority, "High")
        self.assertEqual(todo.category, "Work")
        self.assertEqual(todo.completed, False)
        self.assertIsNotNone(todo.id)

    def test_get_todo_by_id(self):
        """Test retrieving a todo by its ID."""
        added_todo = self.service.add_todo(title="Test Task", category="General")
        retrieved_todo = self.service.get_todo_by_id(added_todo.id)

        self.assertIsNotNone(retrieved_todo)
        self.assertEqual(retrieved_todo.id, added_todo.id)
        self.assertEqual(retrieved_todo.title, added_todo.title)
        self.assertEqual(retrieved_todo.category, added_todo.category)

    def test_get_todo_by_id_not_found(self):
        """Test retrieving a non-existent todo."""
        todo = self.service.get_todo_by_id(999)

        self.assertIsNone(todo)

    def test_get_all_todos(self):
        """Test retrieving all todos."""
        # Add multiple todos
        todo1 = self.service.add_todo(title="Task 1", category="General")
        todo2 = self.service.add_todo(title="Task 2", category="Work")
        todo3 = self.service.add_todo(title="Task 3", category="Personal")

        all_todos = self.service.get_all_todos()

        self.assertEqual(len(all_todos), 3)
        self.assertIn(todo1, all_todos)
        self.assertIn(todo2, all_todos)
        self.assertIn(todo3, all_todos)

    def test_update_todo(self):
        """Test updating a todo's fields."""
        original_todo = self.service.add_todo(
            title="Original Title",
            description="Original Description",
            due_date="2026-12-31",
            priority="Medium",
            category="General"
        )

        updated_todo = self.service.update_todo(
            todo_id=original_todo.id,
            title="Updated Title",
            description="Updated Description",
            due_date="2027-01-01",
            priority="High",
            category="Work"
        )

        self.assertIsNotNone(updated_todo)
        self.assertEqual(updated_todo.title, "Updated Title")
        self.assertEqual(updated_todo.description, "Updated Description")
        self.assertEqual(updated_todo.due_date, "2027-01-01")
        self.assertEqual(updated_todo.priority, "High")
        self.assertEqual(updated_todo.category, "Work")

    def test_delete_todo(self):
        """Test deleting a todo."""
        todo = self.service.add_todo(title="To Delete", category="General")
        initial_count = len(self.service.get_all_todos())

        success = self.service.delete_todo(todo.id)

        self.assertTrue(success)
        final_count = len(self.service.get_all_todos())
        self.assertEqual(final_count, initial_count - 1)

        # Verify the todo is no longer retrievable
        deleted_todo = self.service.get_todo_by_id(todo.id)
        self.assertIsNone(deleted_todo)

    def test_toggle_completion(self):
        """Test toggling a todo's completion status."""
        todo = self.service.add_todo(title="Toggle Task", category="General")

        # Initially should be incomplete
        self.assertFalse(todo.completed)

        # Toggle to complete
        updated_todo = self.service.toggle_completion(todo.id)
        self.assertTrue(updated_todo.completed)

        # Toggle back to incomplete
        updated_again = self.service.toggle_completion(todo.id)
        self.assertFalse(updated_again.completed)

    def test_filter_tasks_by_completion_status(self):
        """Test filtering tasks by completion status."""
        # Add completed and pending tasks
        completed_task = self.service.add_todo(title="Completed", category="General")
        pending_task = self.service.add_todo(title="Pending", category="General")

        # Toggle one to completed
        self.service.toggle_completion(completed_task.id)

        # Filter completed
        completed_todos = self.service.filter_tasks(completion_status=True)
        self.assertEqual(len(completed_todos), 1)
        self.assertEqual(completed_todos[0].id, completed_task.id)

        # Filter pending
        pending_todos = self.service.filter_tasks(completion_status=False)
        self.assertEqual(len(pending_todos), 1)
        self.assertEqual(pending_todos[0].id, pending_task.id)

    def test_filter_tasks_by_priority(self):
        """Test filtering tasks by priority."""
        high_task = self.service.add_todo(title="High Priority", priority="High", category="General")
        medium_task = self.service.add_todo(title="Medium Priority", priority="Medium", category="General")
        low_task = self.service.add_todo(title="Low Priority", priority="Low", category="General")

        # Filter by High
        high_todos = self.service.filter_tasks(priority="High")
        self.assertEqual(len(high_todos), 1)
        self.assertEqual(high_todos[0].id, high_task.id)

        # Filter by Medium
        medium_todos = self.service.filter_tasks(priority="Medium")
        self.assertEqual(len(medium_todos), 1)
        self.assertEqual(medium_todos[0].id, medium_task.id)

    def test_filter_tasks_by_category(self):
        """Test filtering tasks by category."""
        work_task = self.service.add_todo(title="Work Task", category="Work")
        personal_task = self.service.add_todo(title="Personal Task", category="Personal")

        # Filter by Work
        work_todos = self.service.filter_tasks(category="Work")
        self.assertEqual(len(work_todos), 1)
        self.assertEqual(work_todos[0].id, work_task.id)

        # Filter by Personal
        personal_todos = self.service.filter_tasks(category="Personal")
        self.assertEqual(len(personal_todos), 1)
        self.assertEqual(personal_todos[0].id, personal_task.id)

    def test_sort_tasks_by_title(self):
        """Test sorting tasks by title."""
        task_c = self.service.add_todo(title="Task C", category="General")
        task_a = self.service.add_todo(title="Task A", category="General")
        task_b = self.service.add_todo(title="Task B", category="General")

        sorted_tasks = self.service.sort_tasks("title")

        # Should be sorted alphabetically: A, B, C
        self.assertEqual(sorted_tasks[0].id, task_a.id)
        self.assertEqual(sorted_tasks[1].id, task_b.id)
        self.assertEqual(sorted_tasks[2].id, task_c.id)

    def test_sort_tasks_by_priority(self):
        """Test sorting tasks by priority."""
        low_task = self.service.add_todo(title="Low Task", priority="Low", category="General")
        high_task = self.service.add_todo(title="High Task", priority="High", category="General")
        medium_task = self.service.add_todo(title="Medium Task", priority="Medium", category="General")

        sorted_tasks = self.service.sort_tasks("priority")

        # Should be sorted by priority: High, Medium, Low
        self.assertEqual(sorted_tasks[0].id, high_task.id)
        self.assertEqual(sorted_tasks[1].id, medium_task.id)
        self.assertEqual(sorted_tasks[2].id, low_task.id)


if __name__ == '__main__':
    unittest.main()