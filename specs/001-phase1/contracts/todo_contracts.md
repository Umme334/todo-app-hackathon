# API Contracts: Todo Application - Phase I

## Todo Service Contracts

### Add Todo
- **Input**: title (string, required), description (string, optional)
- **Output**: todo object with id, title, description, completed
- **Errors**: Invalid input (empty title)

### List Todos
- **Input**: none
- **Output**: array of todo objects
- **Errors**: none

### Update Todo
- **Input**: id (integer), title (string, optional), description (string, optional)
- **Output**: updated todo object
- **Errors**: Todo not found, invalid input

### Delete Todo
- **Input**: id (integer)
- **Output**: success boolean
- **Errors**: Todo not found

### Mark Todo Complete/Incomplete
- **Input**: id (integer), completed (boolean)
- **Output**: updated todo object
- **Errors**: Todo not found