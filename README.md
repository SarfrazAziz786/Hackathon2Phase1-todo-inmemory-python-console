# Todo Console Application

A simple in-memory todo application with a command-line interface.

## Features

- Add new tasks with titles and optional descriptions
- View all tasks with clear indication of completion status
- Update existing tasks
- Delete tasks with confirmation
- Mark tasks as complete/incomplete

## Architecture

The application follows a three-tier architecture:
- **Models**: Data representation (TodoItem)
- **Services**: Business logic (TodoService)
- **CLI**: User interface (TodoApp)

## Running the Application

```bash
python3 src/cli/todo_app.py
```

## Technology Stack

- Python 3.10+
- In-memory storage using Python data structures
- Menu-driven console interface
- No external dependencies (Python standard library only)