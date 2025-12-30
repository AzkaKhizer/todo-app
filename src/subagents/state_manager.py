"""
StateManager subagent - In-memory state management.

Single source of truth for todo storage and ID generation.
"""
from src.models.todo import Todo


class StateManager:
    """Single source of truth for todo state.

    Manages in-memory storage of todos and generates unique IDs.
    All state modifications go through this class.

    Attributes:
        _todos: Dictionary mapping todo IDs to Todo objects
        _next_id: Counter for generating unique IDs
    """

    def __init__(self) -> None:
        """Initialize empty state with ID counter starting at 1."""
        self._todos: dict[int, Todo] = {}
        self._next_id: int = 1

    def get_all(self) -> list[Todo]:
        """Return all todos sorted by ID.

        Returns:
            List of all todos, sorted by ID in ascending order
        """
        return sorted(self._todos.values(), key=lambda t: t.id)

    def get_by_id(self, id: int) -> Todo | None:
        """Get todo by ID, or None if not found.

        Args:
            id: The ID of the todo to retrieve

        Returns:
            The Todo with the given ID, or None if not found
        """
        return self._todos.get(id)

    def add(self, todo: Todo) -> None:
        """Store a todo in state.

        Args:
            todo: The Todo to store
        """
        self._todos[todo.id] = todo

    def update(self, todo: Todo) -> None:
        """Replace todo with same ID.

        Args:
            todo: The updated Todo (must have existing ID)
        """
        self._todos[todo.id] = todo

    def delete(self, id: int) -> Todo | None:
        """Remove and return todo by ID.

        Args:
            id: The ID of the todo to delete

        Returns:
            The deleted Todo, or None if not found
        """
        return self._todos.pop(id, None)

    def exists(self, id: int) -> bool:
        """Check if todo with ID exists.

        Args:
            id: The ID to check

        Returns:
            True if a todo with the given ID exists, False otherwise
        """
        return id in self._todos

    def generate_id(self) -> int:
        """Generate and return next available ID.

        Returns:
            The next unique ID (incrementing integer)
        """
        current = self._next_id
        self._next_id += 1
        return current

    def count(self) -> int:
        """Return number of todos.

        Returns:
            The total count of todos in storage
        """
        return len(self._todos)
