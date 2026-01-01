from typing import List, Optional
from src.models import Todo


class TodoManager:
    """
    Manages the collection of todos with in-memory storage.
    """
    def __init__(self):
        self._todos: dict[int, Todo] = {}
        self._next_id = 1

    def add_todo(self, title: str, description: str = "") -> Todo:
        """
        Add a new todo with the given title and description.
        The todo is assigned a unique ID and marked as incomplete by default.
        """
        if not title or not title.strip():
            raise ValueError("Title cannot be empty or contain only whitespace")

        todo_id = self._next_id
        self._next_id += 1

        todo = Todo(id=todo_id, title=title.strip(), description=description.strip(), completed=False)
        self._todos[todo_id] = todo
        return todo

    def get_all_todos(self) -> List[Todo]:
        """
        Return a list of all todos.
        """
        return list(self._todos.values())

    def get_todo_by_id(self, todo_id: int) -> Optional[Todo]:
        """
        Return the todo with the given ID, or None if not found.
        """
        return self._todos.get(todo_id)

    def update_todo(self, todo_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Optional[Todo]:
        """
        Update the todo with the given ID.
        Returns the updated todo or None if the todo doesn't exist.
        """
        if todo_id not in self._todos:
            return None

        todo = self._todos[todo_id]

        if title is not None:
            if not title or not title.strip():
                raise ValueError("Title cannot be empty or contain only whitespace")
            todo.title = title.strip()

        if description is not None:
            todo.description = description.strip()

        return todo

    def delete_todo(self, todo_id: int) -> bool:
        """
        Delete the todo with the given ID.
        Returns True if the todo was deleted, False if it didn't exist.
        """
        if todo_id not in self._todos:
            return False

        del self._todos[todo_id]
        return True

    def mark_todo_completed(self, todo_id: int, completed: bool) -> Optional[Todo]:
        """
        Mark the todo with the given ID as completed or incomplete.
        Returns the updated todo or None if the todo doesn't exist.
        """
        if todo_id not in self._todos:
            return None

        todo = self._todos[todo_id]
        todo.completed = completed
        return todo