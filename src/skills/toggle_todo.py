"""
ToggleCompletion skill - Invert completion status of Todo.

Stateless, pure function with no side effects.
"""
from src.models.todo import Todo


def toggle_completion(todo: Todo) -> Todo:
    """Create new Todo with inverted completion status.

    Creates a new Todo instance with the completed field flipped.
    All other fields retain their original values.

    Args:
        todo: Existing Todo to toggle

    Returns:
        Todo: New Todo with flipped completed status

    Preconditions:
        - todo is valid Todo

    Postconditions:
        - Returns new Todo with completed = not todo.completed
        - All other fields (id, title, description) unchanged
        - Original todo is never mutated
    """
    return Todo(
        id=todo.id,
        title=todo.title,
        description=todo.description,
        completed=not todo.completed
    )
