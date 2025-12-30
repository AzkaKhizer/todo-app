"""
Todo domain entity.

Immutable dataclass representing a task item in the Todo application.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Todo:
    """Immutable Todo domain entity.

    Attributes:
        id: Unique positive integer identifier
        title: Task title (non-empty, required)
        description: Task description (optional, may be empty)
        completed: Completion status (default False)
    """
    id: int
    title: str
    description: str = ""
    completed: bool = False
