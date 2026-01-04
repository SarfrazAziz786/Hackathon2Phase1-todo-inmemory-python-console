"""
Enhanced TodoService provides business logic for todo operations with filtering and sorting.
All data is stored in memory using Python data structures.
"""
from typing import List, Optional, Dict, Callable
from src.models.todo_item import TodoItem


class TodoService:
    """
    Service class that handles all enhanced todo-related business logic.
    Uses in-memory storage with auto-incrementing IDs.
    Includes filtering and sorting capabilities.
    """

    def __init__(self):
        """Initialize the service with empty storage and ID counter."""
        self._todos: List[TodoItem] = []
        self._id_counter = 1
        self._id_to_index = {}  # Maps ID to list index for O(1) lookup

    def _get_next_id(self) -> int:
        """Get the next available ID and increment the counter."""
        next_id = self._id_counter
        self._id_counter += 1
        return next_id

    def _get_index_by_id(self, todo_id: int) -> Optional[int]:
        """Get the index of a todo by its ID, or None if not found."""
        return self._id_to_index.get(todo_id)

    def add_todo(self, title: str, description: Optional[str] = None, due_date: Optional[str] = None,
                 priority: str = "Medium", category: str = "General") -> TodoItem:
        """
        Add a new enhanced todo item.

        Args:
            title: Required title for the todo
            description: Optional description for the todo
            due_date: Optional due date in YYYY-MM-DD format
            priority: Priority level ("High", "Medium", "Low") - default "Medium"
            category: Category for the todo - default "General"

        Returns:
            The created TodoItem with assigned ID

        Raises:
            ValueError: If title or category is empty or None, or if due_date format is invalid
        """
        if not title or not title.strip():
            raise ValueError("Title is required and cannot be empty")

        if not category or not category.strip():
            raise ValueError("Category is required and cannot be empty")

        # Create new todo with unique ID
        new_id = self._get_next_id()
        todo = TodoItem(id=new_id, title=title, description=description, completed=False,
                        due_date=due_date, priority=priority, category=category)

        # Add to storage
        self._todos.append(todo)
        self._id_to_index[todo.id] = len(self._todos) - 1

        return todo

    def get_todo_by_id(self, todo_id: int) -> Optional[TodoItem]:
        """
        Get a todo item by its ID.

        Args:
            todo_id: The ID of the todo to retrieve

        Returns:
            The TodoItem if found, None otherwise
        """
        index = self._get_index_by_id(todo_id)
        if index is not None and 0 <= index < len(self._todos):
            return self._todos[index]
        return None

    def get_all_todos(self) -> List[TodoItem]:
        """
        Get all todo items.

        Returns:
            List of all TodoItems
        """
        return self._todos.copy()  # Return a copy to prevent external modification

    def update_todo(self, todo_id: int, title: Optional[str] = None, description: Optional[str] = None,
                    due_date: Optional[str] = None, priority: Optional[str] = None,
                    category: Optional[str] = None) -> Optional[TodoItem]:
        """
        Update a todo item's fields.

        Args:
            todo_id: ID of the todo to update
            title: New title (optional)
            description: New description (optional)
            due_date: New due date (optional)
            priority: New priority (optional)
            category: New category (optional)

        Returns:
            Updated TodoItem if found, None otherwise

        Raises:
            ValueError: If provided values are invalid (empty title/category, wrong date format, etc.)
        """
        index = self._get_index_by_id(todo_id)
        if index is None or index >= len(self._todos):
            return None

        todo = self._todos[index]

        # Validate and update fields if provided
        if title is not None:
            if not title or not title.strip():
                raise ValueError("Title cannot be empty")
            todo.title = title.strip()

        if description is not None:
            todo.description = description.strip() if description else None

        if due_date is not None:
            if due_date.strip() == "":  # Allow empty string to clear due date
                todo.due_date = None
            else:
                # Validate date format
                try:
                    from datetime import datetime
                    datetime.strptime(due_date, '%Y-%m-%d')
                except ValueError:
                    raise ValueError(f"Date '{due_date}' does not match format YYYY-MM-DD")
                todo.due_date = due_date

        if priority is not None:
            if priority not in ["High", "Medium", "Low"]:
                raise ValueError(f"Priority must be one of 'High', 'Medium', 'Low', got '{priority}'")
            todo.priority = priority

        if category is not None:
            if not category or not category.strip():
                raise ValueError("Category cannot be empty")
            todo.category = category.strip()

        return todo

    def delete_todo(self, todo_id: int) -> bool:
        """
        Delete a todo item by ID.

        Args:
            todo_id: ID of the todo to delete

        Returns:
            True if deleted, False if not found
        """
        index = self._get_index_by_id(todo_id)
        if index is None or index >= len(self._todos):
            return False

        # Remove from storage
        del self._todos[index]

        # Update the ID to index mapping for items after the deleted one
        # Shift indices for items that come after the deleted item
        for i in range(index, len(self._todos)):
            self._id_to_index[self._todos[i].id] = i

        # Remove the deleted item's ID from the mapping
        del self._id_to_index[todo_id]

        return True

    def toggle_completion(self, todo_id: int) -> Optional[TodoItem]:
        """
        Toggle the completion status of a todo item.

        Args:
            todo_id: ID of the todo to toggle

        Returns:
            Updated TodoItem if found, None otherwise
        """
        index = self._get_index_by_id(todo_id)
        if index is None or index >= len(self._todos):
            return None

        todo = self._todos[index]
        todo.completed = not todo.completed  # Toggle completion status
        return todo

    def get_completed_todos(self) -> List[TodoItem]:
        """
        Get all completed todo items.

        Returns:
            List of completed TodoItems
        """
        return [todo for todo in self._todos if todo.completed]

    def get_pending_todos(self) -> List[TodoItem]:
        """
        Get all pending (not completed) todo items.

        Returns:
            List of pending TodoItems
        """
        return [todo for todo in self._todos if not todo.completed]

    def filter_tasks(self, completion_status: Optional[bool] = None,
                     priority: Optional[str] = None,
                     category: Optional[str] = None) -> List[TodoItem]:
        """
        Filter tasks by criteria.

        Args:
            completion_status: Filter by completion status (True for completed, False for pending)
            priority: Filter by priority level
            category: Filter by category

        Returns:
            List of TodoItems matching the criteria
        """
        filtered_todos = self._todos.copy()

        if completion_status is not None:
            filtered_todos = [todo for todo in filtered_todos if todo.completed == completion_status]

        if priority is not None:
            filtered_todos = [todo for todo in filtered_todos if todo.priority == priority]

        if category is not None:
            filtered_todos = [todo for todo in filtered_todos if todo.category == category]

        return filtered_todos

    def sort_tasks(self, sort_by: str) -> List[TodoItem]:
        """
        Sort tasks by criteria.

        Args:
            sort_by: Sort by "due_date", "priority", or "title"

        Returns:
            List of TodoItems sorted by the criteria
        """
        if sort_by == "due_date":
            # Sort by due date, with tasks without due date at the end
            def sort_key(todo):
                if todo.due_date is None:
                    # Return a date far in the future to put tasks without due date at the end
                    from datetime import datetime
                    return datetime.max
                try:
                    return datetime.strptime(todo.due_date, '%Y-%m-%d')
                except ValueError:
                    # If date is invalid, return a far future date
                    from datetime import datetime
                    return datetime.max
            return sorted(self._todos, key=sort_key)

        elif sort_by == "priority":
            # Define priority order: High > Medium > Low
            priority_order = {"High": 0, "Medium": 1, "Low": 2}
            return sorted(self._todos, key=lambda todo: priority_order[todo.priority])

        elif sort_by == "title":
            # Sort alphabetically by title
            return sorted(self._todos, key=lambda todo: todo.title.lower())

        else:
            # Return unsorted list if sort_by is not recognized
            return self._todos.copy()

    def get_overdue_todos(self) -> List[TodoItem]:
        """
        Get all overdue todo items.

        Returns:
            List of overdue TodoItems (not completed and past due date)
        """
        return [todo for todo in self._todos if todo.is_overdue()]