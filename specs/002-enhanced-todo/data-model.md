# Data Model: Enhanced Todo Console Functionality

## Enhanced TodoItem Entity

### Fields
- **id**: integer (unique identifier, auto-generated)
- **title**: string (required, non-empty)
- **description**: string (optional, can be empty)
- **completed**: boolean (default: False)
- **due_date**: string (optional, date format: YYYY-MM-DD)
- **priority**: string (required, values: "High", "Medium", "Low")
- **category**: string (required, non-empty)

### Validation Rules
- id: Must be unique across all TodoItems, auto-incremented
- title: Required field, minimum length 1 character
- description: Optional field, can be empty
- completed: Boolean value, defaults to False when creating new items
- due_date: Optional field, if provided must follow YYYY-MM-DD format
- priority: Required field, must be one of "High", "Medium", "Low"
- category: Required field, minimum length 1 character

### State Transitions
- **Creation**: id assigned, title set, description set (optional), due_date set (optional), priority set, category set, completed = False
- **Update**: title, description, due_date, priority, and/or category can be modified, id remains constant
- **Completion Toggle**: completed status switches between True and False
- **Deletion**: item is removed from storage

## Enhanced Data Storage Structure

### In-Memory Storage
- **Primary Storage**: Python list to maintain order of items
- **Index Structure**: Python dictionary mapping id to index for O(1) lookup
- **Auto-increment Counter**: Integer to track next available ID

### Storage Operations
- **Create**: Add item to list, update index mapping, increment ID counter
- **Read**: Access by index using ID mapping
- **Update**: Modify item in place using ID mapping
- **Delete**: Remove from list and index mapping, update indices of subsequent items

## Filtering Criteria

### Filter Types
- **Completion Status**: Filter by completed (True) or pending (False)
- **Priority**: Filter by "High", "Medium", or "Low"
- **Category**: Filter by specific category value

### Sorting Criteria
- **Due Date**: Sort by due date (tasks without due date come last)
- **Priority**: Sort by priority (High, Medium, Low)
- **Title**: Sort alphabetically by title

## Priority Enum Pattern

### Valid Values
- **High**: Highest priority tasks
- **Medium**: Medium priority tasks
- **Low**: Lowest priority tasks