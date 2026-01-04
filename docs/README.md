# Enhanced Todo Console Application

A fully interactive console-based Todo application that allows users to manage tasks with enhanced metadata including due dates, priorities, and categories, with filtering and sorting capabilities.

## Features

- Add tasks with title, description, due date, priority, and category
- View all tasks with clear indication of completion status and overdue tasks
- Update task details (title, description, due date, priority, category)
- Delete tasks with confirmation
- Mark tasks as complete/incomplete
- Filter tasks by completion status, priority, or category
- Sort tasks by due date, priority, or title
- In-memory storage with no external persistence

## Running the Application

```bash
python src/cli/todo_app.py
```

## Architecture

The application follows a three-tier architecture:
- **Models**: Data representation (TodoItem)
- **Services**: Business logic (TodoService)
- **CLI**: User interface (TodoApp)

## Technology Stack

- Python 3.10+
- Python standard library only (no external dependencies)
- In-memory storage using Python data structures

## Menu Options

1. Add Task - Create a new task with all enhanced metadata
2. View Tasks - Display all tasks with their details
3. Update Task - Modify existing task details
4. Delete Task - Remove a task after confirmation
5. Mark Task Complete - Toggle completion status
6. Filter Tasks - Show tasks matching specific criteria
7. Sort Tasks - Organize tasks by different criteria
8. Exit - Quit the application