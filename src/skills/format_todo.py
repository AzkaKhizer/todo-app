"""
FormatTodo skill - Convert Todo to formatted display strings.

Stateless, pure function with no side effects.
"""
from src.models.todo import Todo


def format_todo(todo: Todo) -> str:
    """Format a single todo for display.

    Creates a formatted string representation of a todo item
    suitable for console display.

    Args:
        todo: Todo to format

    Returns:
        str: Formatted string representation

    Format:
        "ID  | Status | Title                | Description"
        "1   | [ ]    | Buy groceries        | Milk, eggs"
        "2   | [x]    | Call mom             | -"
    """
    status = "[x]" if todo.completed else "[ ]"
    desc = todo.description if todo.description else "-"

    # Format with fixed-width columns for alignment
    return f"{todo.id:<4}| {status} | {todo.title:<20} | {desc}"


def format_todo_list(todos: list[Todo]) -> str:
    """Format a list of todos with header.

    Creates a complete formatted table of todos with column headers,
    suitable for console display.

    Args:
        todos: List of todos to format

    Returns:
        str: Complete formatted table with header

    Empty List:
        Returns: "No todos found."
    """
    if not todos:
        return "No todos found."

    # Header
    header = "ID  | Status | Title                | Description"
    separator = "-" * len(header)

    # Format each todo
    lines = [header, separator]
    for todo in todos:
        lines.append(format_todo(todo))

    return "\n".join(lines)
