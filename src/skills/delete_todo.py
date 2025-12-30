"""
DeleteTodo skill - Remove Todo from list by ID.

Stateless, pure function with no side effects.
"""
from src.models.todo import Todo


def delete_todo(todos: list[Todo], id: int) -> tuple[list[Todo], Todo | None]:
    """Remove a todo from the list by ID.

    Creates a new list without the specified todo. Does not mutate the input list.

    Args:
        todos: Current list of todos
        id: ID of todo to remove

    Returns:
        Tuple of (new_list, removed_todo):
        - new_list: List without the deleted todo
        - removed_todo: The deleted Todo, or None if not found

    Preconditions:
        - id > 0

    Postconditions:
        - If found: new_list has len(todos) - 1 items
        - If not found: new_list equals todos (new copy), removed_todo is None
        - Original todos list is never mutated
    """
    removed_todo: Todo | None = None
    new_list: list[Todo] = []

    for todo in todos:
        if todo.id == id:
            removed_todo = todo
        else:
            new_list.append(todo)

    return (new_list, removed_todo)
