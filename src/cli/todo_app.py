"""
Enhanced Todo Console Application - Main CLI interface
"""
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

from src.services.todo_service import TodoService


class TodoApp:
    """
    Main CLI application for the Enhanced Todo console application.
    Provides a menu-driven interface for enhanced todo operations with metadata.
    """

    def __init__(self):
        """Initialize the application with a TodoService."""
        self.service = TodoService()
        self.running = True

    def display_menu(self):
        """Display the main menu options."""
        print("\n=== Enhanced Todo Console Application ===")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete")
        print("6. Filter Tasks")
        print("7. Sort Tasks")
        print("8. Exit")
        print("========================================")

    def get_user_choice(self):
        """Get user's menu choice with validation."""
        while True:
            try:
                choice = input("Enter your choice (1-8): ").strip()
                if choice in ['1', '2', '3', '4', '5', '6', '7', '8']:
                    return choice
                else:
                    print("Invalid choice. Please enter a number between 1 and 8.")
            except (EOFError, KeyboardInterrupt):
                print("\nExiting application...")
                return '8'

    def add_task(self):
        """Handle adding a new task with enhanced metadata."""
        print("\n--- Add New Task ---")
        try:
            title = input("Enter task title (required): ").strip()
            if not title:
                print("Error: Title is required.")
                return

            description_input = input("Enter task description (optional, press Enter to skip): ").strip()
            description = description_input if description_input else None

            # Get due date with validation
            due_date = None
            while True:
                due_date_input = input("Enter due date (YYYY-MM-DD, optional, press Enter to skip): ").strip()
                if not due_date_input:
                    break  # User chose to skip
                try:
                    from datetime import datetime
                    datetime.strptime(due_date_input, '%Y-%m-%d')
                    due_date = due_date_input
                    break
                except ValueError:
                    print("Invalid date format. Please enter date in YYYY-MM-DD format.")

            # Get priority with numbered menu
            print("Select priority:")
            print("1. High")
            print("2. Medium")
            print("3. Low")
            priority = None
            while priority is None:
                priority_input = input("Enter priority (1-3): ").strip()
                if priority_input == '1':
                    priority = "High"
                elif priority_input == '2':
                    priority = "Medium"
                elif priority_input == '3':
                    priority = "Low"
                else:
                    print("Invalid choice. Please enter 1, 2, or 3.")

            # Get category
            category = input("Enter task category (required): ").strip()
            if not category:
                print("Error: Category is required.")
                return

            todo = self.service.add_todo(
                title=title,
                description=description,
                due_date=due_date,
                priority=priority,
                category=category
            )
            print(f"Task added successfully! ID: {todo.id}, Title: {todo.title}")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def view_tasks(self):
        """Handle viewing all tasks with enhanced metadata."""
        print("\n--- All Tasks ---")
        todos = self.service.get_all_todos()

        if not todos:
            print("No tasks found.")
            return

        for todo in todos:
            status = "✓" if todo.completed else "○"
            overdue = " (OVERDUE)" if todo.is_overdue() else ""
            due_str = f" | Due: {todo.due_date}" if todo.due_date else ""
            print(f"[{status}]{overdue} ID: {todo.id} | Title: {todo.title}")
            print(f"    Priority: {todo.priority} | Category: {todo.category}{due_str}")
            if todo.description:
                print(f"    Description: {todo.description}")
        print(f"Total tasks: {len(todos)}")

    def update_task(self):
        """Handle updating a task with enhanced metadata."""
        print("\n--- Update Task ---")
        try:
            task_id_input = input("Enter task ID to update: ").strip()
            if not task_id_input.isdigit():
                print("Error: Task ID must be a number.")
                return

            task_id = int(task_id_input)
            existing_task = self.service.get_todo_by_id(task_id)
            if not existing_task:
                print(f"Error: Task with ID {task_id} not found.")
                return

            print(f"Current task: {existing_task.title}")
            print(f"Current description: {existing_task.description or 'None'}")
            print(f"Current due date: {existing_task.due_date or 'None'}")
            print(f"Current priority: {existing_task.priority}")
            print(f"Current category: {existing_task.category}")

            # Get new title (or keep current)
            new_title = input(f"Enter new title (current: '{existing_task.title}', press Enter to keep current): ").strip()
            new_title = new_title if new_title else existing_task.title

            # Get new description (or keep current)
            new_description = input(f"Enter new description (current: '{existing_task.description or 'None'}', press Enter to keep current): ").strip()
            new_description = new_description if new_description != "" else existing_task.description

            # Get new due date (or keep current)
            new_due_date = input(f"Enter new due date (YYYY-MM-DD, current: '{existing_task.due_date or 'None'}', press Enter to keep current): ").strip()
            if new_due_date == "":
                new_due_date = existing_task.due_date  # Keep current
            elif new_due_date.lower() == "none" or new_due_date.lower() == "null":
                new_due_date = None  # Clear due date
            else:
                # Validate the new date
                from datetime import datetime
                try:
                    datetime.strptime(new_due_date, '%Y-%m-%d')
                except ValueError:
                    print(f"Invalid date format: {new_due_date}. Keeping current due date.")
                    new_due_date = existing_task.due_date

            # Get new priority (or keep current)
            new_priority = input(f"Enter new priority (High/Medium/Low, current: '{existing_task.priority}', press Enter to keep current): ").strip()
            if new_priority == "":
                new_priority = existing_task.priority  # Keep current
            elif new_priority not in ["High", "Medium", "Low"]:
                print(f"Invalid priority: {new_priority}. Keeping current priority.")
                new_priority = existing_task.priority

            # Get new category (or keep current)
            new_category = input(f"Enter new category (current: '{existing_task.category}', press Enter to keep current): ").strip()
            new_category = new_category if new_category else existing_task.category

            # Update the task
            updated_task = self.service.update_todo(
                todo_id=task_id,
                title=new_title,
                description=new_description,
                due_date=new_due_date,
                priority=new_priority,
                category=new_category
            )

            if updated_task:
                print(f"Task updated successfully! ID: {updated_task.id}, Title: {updated_task.title}")
            else:
                print("Failed to update task.")

        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def delete_task(self):
        """Handle deleting a task."""
        print("\n--- Delete Task ---")
        try:
            task_id_input = input("Enter task ID to delete: ").strip()
            if not task_id_input.isdigit():
                print("Error: Task ID must be a number.")
                return

            task_id = int(task_id_input)
            existing_task = self.service.get_todo_by_id(task_id)
            if not existing_task:
                print(f"Error: Task with ID {task_id} not found.")
                return

            print(f"About to delete: {existing_task.title}")
            if existing_task.description:
                print(f"Description: {existing_task.description}")
            print(f"Due date: {existing_task.due_date or 'None'}")
            print(f"Priority: {existing_task.priority}")
            print(f"Category: {existing_task.category}")

            confirmation = input("Are you sure you want to delete this task? (yes/no): ").strip().lower()
            if confirmation in ['yes', 'y']:
                success = self.service.delete_todo(task_id)
                if success:
                    print(f"Task with ID {task_id} deleted successfully.")
                else:
                    print("Failed to delete task.")
            else:
                print("Deletion cancelled.")

        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def mark_task_complete(self):
        """Handle marking a task as complete/incomplete."""
        print("\n--- Mark Task Complete/Incomplete ---")
        try:
            task_id_input = input("Enter task ID to toggle completion status: ").strip()
            if not task_id_input.isdigit():
                print("Error: Task ID must be a number.")
                return

            task_id = int(task_id_input)
            existing_task = self.service.get_todo_by_id(task_id)
            if not existing_task:
                print(f"Error: Task with ID {task_id} not found.")
                return

            current_status = "completed" if existing_task.completed else "pending"
            new_status = "pending" if existing_task.completed else "completed"

            updated_task = self.service.toggle_completion(task_id)
            if updated_task:
                print(f"Task status updated successfully! ID: {updated_task.id}, Status: {new_status}")
            else:
                print("Failed to update task status.")

        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def filter_tasks(self):
        """Handle filtering tasks by criteria."""
        print("\n--- Filter Tasks ---")
        print("Select filter criteria:")
        print("1. Completion Status")
        print("2. Priority")
        print("3. Category")
        print("4. Back to main menu")

        filter_choice = input("Enter your choice (1-4): ").strip()

        if filter_choice == '1':
            print("Filter by completion status:")
            print("1. Completed")
            print("2. Pending")
            status_choice = input("Enter your choice (1-2): ").strip()
            completion_status = True if status_choice == '1' else False if status_choice == '2' else None
            if completion_status is not None:
                filtered_todos = self.service.filter_tasks(completion_status=completion_status)
            else:
                print("Invalid choice. Showing all tasks.")
                return

        elif filter_choice == '2':
            print("Filter by priority:")
            print("1. High")
            print("2. Medium")
            print("3. Low")
            priority_choice = input("Enter your choice (1-3): ").strip()
            if priority_choice == '1':
                priority = "High"
            elif priority_choice == '2':
                priority = "Medium"
            elif priority_choice == '3':
                priority = "Low"
            else:
                print("Invalid choice. Showing all tasks.")
                return
            filtered_todos = self.service.filter_tasks(priority=priority)

        elif filter_choice == '3':
            category = input("Enter category to filter by: ").strip()
            if category:
                filtered_todos = self.service.filter_tasks(category=category)
            else:
                print("Invalid category. Showing all tasks.")
                return

        elif filter_choice == '4':
            return
        else:
            print("Invalid choice. Showing all tasks.")
            return

        # Display filtered results
        if not filtered_todos:
            print("No tasks match the filter criteria.")
            return

        print("\n--- Filtered Tasks ---")
        for todo in filtered_todos:
            status = "✓" if todo.completed else "○"
            overdue = " (OVERDUE)" if todo.is_overdue() else ""
            due_str = f" | Due: {todo.due_date}" if todo.due_date else ""
            print(f"[{status}]{overdue} ID: {todo.id} | Title: {todo.title}")
            print(f"    Priority: {todo.priority} | Category: {todo.category}{due_str}")
            if todo.description:
                print(f"    Description: {todo.description}")
        print(f"Total filtered tasks: {len(filtered_todos)}")

    def sort_tasks(self):
        """Handle sorting tasks by criteria."""
        print("\n--- Sort Tasks ---")
        print("Select sort criteria:")
        print("1. By Due Date")
        print("2. By Priority")
        print("3. By Title")
        print("4. Back to main menu")

        sort_choice = input("Enter your choice (1-4): ").strip()

        if sort_choice == '1':
            sorted_todos = self.service.sort_tasks("due_date")
        elif sort_choice == '2':
            sorted_todos = self.service.sort_tasks("priority")
        elif sort_choice == '3':
            sorted_todos = self.service.sort_tasks("title")
        elif sort_choice == '4':
            return
        else:
            print("Invalid choice. Showing all tasks unsorted.")
            sorted_todos = self.service.get_all_todos()

        # Display sorted results
        if not sorted_todos:
            print("No tasks to display.")
            return

        print("\n--- Sorted Tasks ---")
        for todo in sorted_todos:
            status = "✓" if todo.completed else "○"
            overdue = " (OVERDUE)" if todo.is_overdue() else ""
            due_str = f" | Due: {todo.due_date}" if todo.due_date else ""
            print(f"[{status}]{overdue} ID: {todo.id} | Title: {todo.title}")
            print(f"    Priority: {todo.priority} | Category: {todo.category}{due_str}")
            if todo.description:
                print(f"    Description: {todo.description}")
        print(f"Total sorted tasks: {len(sorted_todos)}")

    def run(self):
        """Main application loop."""
        print("Welcome to the Enhanced Todo Console Application!")
        print("This application stores all data in memory only.")

        while self.running:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == '1':
                self.add_task()
            elif choice == '2':
                self.view_tasks()
            elif choice == '3':
                self.update_task()
            elif choice == '4':
                self.delete_task()
            elif choice == '5':
                self.mark_task_complete()
            elif choice == '6':
                self.filter_tasks()
            elif choice == '7':
                self.sort_tasks()
            elif choice == '8':
                print("Thank you for using the Enhanced Todo Console Application. Goodbye!")
                self.running = False


def main():
    """Main entry point for the application."""
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()