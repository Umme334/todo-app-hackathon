from dataclasses import dataclass
from typing import Optional


@dataclass
class Todo:
    """
    Represents a todo item with ID, title, description, and completion status.
    """
    id: int
    title: str
    description: str = ""
    completed: bool = False

    def __post_init__(self):
        if not self.title or not self.title.strip():
            raise ValueError("Title cannot be empty or contain only whitespace")