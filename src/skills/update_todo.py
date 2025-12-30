"""
UpdateTodo skill - Create updated Todo with new field values.

Stateless, pure function with no side effects.
"""
from src.models.todo import Todo


def update_todo(
    todo: Todo,
    title: str | None = None,
    description: str | None = None
) -> Todo:
    """Create updated Todo with new field values.

    Creates a new Todo instance with updated fields. Fields not provided
    (None) retain their original values from the input todo.

    Args:
        todo: Existing Todo to update
        title: New title, or None to keep existing
        description: New description, or None to keep existing

    Returns:
        Todo: New Todo instance with updated fields

    Preconditions:
        - todo is valid Todo
        - If title provided: title.strip() != ""

    Postconditions:
        - Returns new Todo with same id and completed status
        - Updated fields reflect new values
        - Unchanged fields preserve original values
        - Original todo is never mutated
    """
    return Todo(
        id=todo.id,
        title=title if title is not None else todo.title,
        description=description if description is not None else todo.description,
        completed=todo.completed
    )
