# Todo Application API Contracts

## Todo Item Schema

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
  }
}
```

## Operations

### Add Todo
- **Input**: title (string), description (optional string)
- **Output**: Created TodoItem with assigned ID
- **Validation**: Title must not be empty

### View Todos
- **Input**: None
- **Output**: Array of all TodoItems

### Update Todo
- **Input**: ID (integer), new title (optional), new description (optional)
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