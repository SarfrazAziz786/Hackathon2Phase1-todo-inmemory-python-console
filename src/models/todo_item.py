"""
Enhanced TodoItem data model representing a single todo task with metadata.
"""
from datetime import datetime
from typing import Optional


class TodoItem:
    """
    Represents a single todo item in the application with enhanced metadata.

    Attributes:
        id: Unique integer identifier
        title: Required string title
        description: Optional string description
        completed: Boolean indicating completion status (default False)
        due_date: Optional date string in YYYY-MM-DD format
        priority: String priority level (High, Medium, Low)
        category: Required string category
    """

    def __init__(self, id: int, title: str, description: Optional[str] = None, completed: bool = False,
                 due_date: Optional[str] = None, priority: str = "Medium", category: str = "General"):
        """
        Initialize a TodoItem instance.

        Args:
            id: Unique integer identifier
            title: Required title string
            description: Optional description string (default None)
            completed: Boolean completion status (default False)
            due_date: Optional due date string in YYYY-MM-DD format
            priority: Priority level (default "Medium", must be one of "High", "Medium", "Low")
            category: Category string (default "General")
        """
        if not title or not title.strip():
            raise ValueError("Title is required and cannot be empty")

        if not category or not category.strip():
            raise ValueError("Category is required and cannot be empty")

        if priority not in ["High", "Medium", "Low"]:
            raise ValueError(f"Priority must be one of 'High', 'Medium', 'Low', got '{priority}'")

        if due_date is not None:
            self._validate_date_format(due_date)

        self.id = id
        self.title = title.strip()
        self.description = description.strip() if description else None
        self.completed = completed
        self.due_date = due_date
        self.priority = priority
        self.category = category.strip()

    def _validate_date_format(self, date_str: str):
        """Validate that the date string follows YYYY-MM-DD format."""
        try:
            datetime.strptime(date_str, '%Y-%m-%d')
        except ValueError:
            raise ValueError(f"Date '{date_str}' does not match format YYYY-MM-DD")

    def is_overdue(self) -> bool:
        """Check if the task is overdue (not completed and past due date)."""
        if self.completed or not self.due_date:
            return False

        try:
            due = datetime.strptime(self.due_date, '%Y-%m-%d')
            today = datetime.today()
            return due.date() < today.date()
        except ValueError:
            # If date is invalid, consider it not overdue
            return False

    def __repr__(self):
        """String representation of the TodoItem."""
        return (f"TodoItem(id={self.id}, title='{self.title}', description='{self.description}', "
                f"completed={self.completed}, due_date='{self.due_date}', priority='{self.priority}', "
                f"category='{self.category}')")

    def __eq__(self, other):
        """Check equality with another TodoItem."""
        if not isinstance(other, TodoItem):
            return False
        return (self.id == other.id and
                self.title == other.title and
                self.description == other.description and
                self.completed == other.completed and
                self.due_date == other.due_date and
                self.priority == other.priority and
                self.category == other.category)

    def to_dict(self):
        """Convert the TodoItem to a dictionary representation."""
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'completed': self.completed,
            'due_date': self.due_date,
            'priority': self.priority,
            'category': self.category
        }

    @classmethod
    def from_dict(cls, data: dict):
        """Create a TodoItem from a dictionary representation."""
        return cls(
            id=data['id'],
            title=data['title'],
            description=data.get('description'),
            completed=data.get('completed', False),
            due_date=data.get('due_date'),
            priority=data.get('priority', 'Medium'),
            category=data.get('category', 'General')
        )