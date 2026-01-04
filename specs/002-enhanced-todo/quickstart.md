# Quickstart Guide: Enhanced Todo Console App

## Running the Application

1. Ensure Python 3.10 or higher is installed on your system
2. Navigate to the project root directory
3. Run the application:
   ```bash
   python src/cli/todo_app.py
   ```

## Using the Application

When the application starts, you'll see a menu with the following options:

1. **Add Task**: Creates a new todo item with title, due date, priority, and category
2. **View Tasks**: Displays all todo items with their ID, title, due date, priority, category, and completion status
3. **Update Task**: Modifies the title, description, due date, priority, or category of an existing task
4. **Delete Task**: Removes a task after confirmation
5. **Mark Task Complete**: Toggles the completion status of a task
6. **Filter Tasks**: Filters tasks by completion status, priority, or category
7. **Sort Tasks**: Sorts tasks by due date, priority, or title
8. **Exit**: Quits the application

## Example Usage

1. Select option 1 to add a task, enter a title, optional description, due date (YYYY-MM-DD), priority (1-3), and category
2. Select option 2 to view all tasks with enhanced metadata
3. Use option 6 to filter tasks by criteria
4. Use option 7 to sort tasks by criteria
5. Use option 8 to exit the application

## Development Setup

1. Clone the repository
2. Navigate to the project directory
3. Run the application as shown above

## Testing

Run the unit tests to verify functionality:
```bash
python -m pytest tests/
```