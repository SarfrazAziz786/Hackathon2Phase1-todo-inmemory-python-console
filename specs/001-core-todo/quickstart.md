# Quickstart Guide: Todo In-Memory Console App

## Running the Application

1. Ensure Python 3.10 or higher is installed on your system
2. Navigate to the project root directory
3. Run the application:
   ```bash
   python src/cli/todo_app.py
   ```

## Using the Application

When the application starts, you'll see a menu with the following options:

1. **Add Task**: Creates a new todo item with a title and optional description
2. **View Tasks**: Displays all todo items with their ID and completion status
3. **Update Task**: Modifies the title or description of an existing task
4. **Delete Task**: Removes a task after confirmation
5. **Mark Task Complete**: Toggles the completion status of a task
6. **Exit**: Quits the application

## Example Usage

1. Select option 1 to add a task, enter a title and optional description
2. Select option 2 to view all tasks
3. Use option 5 to mark tasks as complete/incomplete
4. Use option 6 to exit the application

## Development Setup

1. Clone the repository
2. Navigate to the project directory
3. Run the application as shown above

## Testing

Run the unit tests to verify functionality:
```bash
python -m pytest tests/
```