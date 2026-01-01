# Data Model: Todo Application - Phase I

## Todo Entity

### Fields
- **id**: integer - Unique identifier assigned automatically when todo is created
- **title**: string - Non-empty string representing the todo's title (required)
- **description**: string - String providing additional details about the todo (optional, may be empty)
- **completed**: boolean - Boolean value indicating whether the todo is completed (default: false)

### Validation Rules
- ID must be unique within the application session
- Title must not be empty or contain only whitespace
- Completed status must be a boolean value

### State Transitions
- New todo: `completed = false` (default)
- Updated todo: `completed` can be set to `true` or `false`
- Deleted todo: Removed from storage entirely

## Storage Model

### In-Memory Storage Structure
- **todos**: Dictionary mapping integer IDs to Todo objects
- **next_id**: Integer counter to assign unique IDs to new todos

### Operations
- **Create**: Add new Todo object to the todos dictionary with auto-assigned ID
- **Read**: Retrieve Todo object by ID from the todos dictionary
- **Update**: Modify existing Todo object in the todos dictionary
- **Delete**: Remove Todo object from the todos dictionary by ID