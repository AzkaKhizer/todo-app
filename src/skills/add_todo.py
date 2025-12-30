"""
AddTodo skill - Create new Todo entity.

Stateless, pure function with no side effects.
"""
from src.models.todo import Todo


def add_todo(id: int, title: str, description: str = "") -> Todo:
    """Create a new Todo entity.

    Args:
        id: Unique positive integer identifier (pre-assigned by StateManager)
        title: Non-empty task title (pre-validated)
        description: Optional task description (default empty string)

    Returns:
        Todo: New immutable Todo instance with completed=False

    Preconditions:
        - id > 0
        - title.strip() != ""

    Postconditions:
        - Returns Todo with given id, title, description
        - completed is False
    """
    return Todo(
        id=id,
        title=title,
        description=description,
        completed=False
    )
