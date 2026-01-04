# Enhanced Todo Application API Contracts

## Enhanced Todo Item Schema

```json
{
  "id": {
    "type": "integer",
    "required": true,
    "description": "Unique identifier for the todo item"
  },
  "title": {
    "type": "string",
    "required": true,
    "minLength": 1,
    "description": "Title of the todo item"
  },
  "description": {
    "type": "string",
    "required": false,
    "description": "Optional description of the todo item"
  },
  "completed": {
    "type": "boolean",
    "required": true,
    "default": false,
    "description": "Completion status of the todo item"
  },
  "due_date": {
    "type": "string",
    "required": false,
    "format": "YYYY-MM-DD",
    "description": "Optional due date in YYYY-MM-DD format"
  },
  "priority": {
    "type": "string",
    "required": true,
    "enum": ["High", "Medium", "Low"],
    "description": "Priority level of the todo item"
  },
  "category": {
    "type": "string",
    "required": true,
    "description": "Category of the todo item"
  }
}
```

## Operations

### Add Todo
- **Input**: title (string), description (optional string), due_date (optional date string), priority (string: High/Medium/Low), category (string)
- **Output**: Created TodoItem with assigned ID
- **Validation**: Title and category must not be empty, due_date must follow YYYY-MM-DD format if provided

### View Todos
- **Input**: None
- **Output**: Array of all TodoItems

### Update Todo
- **Input**: ID (integer), new title (optional), new description (optional), new due_date (optional), new priority (optional), new category (optional)
- **Output**: Updated TodoItem
- **Validation**: Todo with ID must exist

### Delete Todo
- **Input**: ID (integer)
- **Output**: Success confirmation
- **Validation**: Todo with ID must exist

### Toggle Completion
- **Input**: ID (integer)
- **Output**: Updated TodoItem with toggled completion status
- **Validation**: Todo with ID must exist

### Filter Todos
- **Input**: filter criteria (completion status, priority, or category)
- **Output**: Array of TodoItems matching the criteria

### Sort Todos
- **Input**: sort criteria (due date, priority, or title)
- **Output**: Array of TodoItems sorted by the criteria