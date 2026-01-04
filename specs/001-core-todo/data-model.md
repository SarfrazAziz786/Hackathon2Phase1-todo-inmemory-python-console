# Data Model: Core Todo Functionality

## TodoItem Entity

### Fields
- **id**: integer (unique identifier, auto-generated)
- **title**: string (required, non-empty)
- **description**: string (optional, can be empty)
- **completed**: boolean (default: False)

### Validation Rules
- id: Must be unique across all TodoItems, auto-incremented
- title: Required field, minimum length 1 character
- description: Optional field, can be empty
- completed: Boolean value, defaults to False when creating new items

### State Transitions
- **Creation**: id assigned, title set, description set (optional), completed = False
- **Update**: title and/or description can be modified, id remains constant
- **Completion Toggle**: completed status switches between True and False
- **Deletion**: item is removed from storage

## Data Storage Structure

### In-Memory Storage
- **Primary Storage**: Python list to maintain order of items
- **Index Structure**: Python dictionary mapping id to index for O(1) lookup
- **Auto-increment Counter**: Integer to track next available ID

### Storage Operations
- **Create**: Add item to list, update index mapping, increment ID counter
- **Read**: Access by index using ID mapping
- **Update**: Modify item in place using ID mapping
- **Delete**: Remove from list and index mapping, update indices of subsequent items