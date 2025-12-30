"""
FormatAgent subagent - Display formatting orchestration.

Delegates to FormatTodo skill for actual formatting.
Provides consistent output formatting for all display scenarios.
"""
from src.models.todo import Todo
from src.skills.format_todo import format_todo, format_todo_list


class FormatAgent:
    """Format todos for display output.

    Orchestrates formatting using the FormatTodo skill.
    Provides additional message formatting for operations.
    """

    def format_single(self, todo: Todo) -> str:
        """Format a single todo for display.

        Args:
            todo: The Todo to format

        Returns:
            Formatted string representation of the todo
        """
        return format_todo(todo)

    def format_list(self, todos: list[Todo]) -> str:
        """Format todo list with header and rows.

        Args:
            todos: List of todos to format

        Returns:
            Complete formatted table with header, or empty message
        """
        return format_todo_list(todos)

    def format_empty_message(self) -> str:
        """Return message for empty todo list.

        Returns:
            User-friendly message indicating no todos exist
        """
        return "No todos found."

    def format_success_message(self, operation: str, todo: Todo) -> str:
        """Format operation success confirmation.

        Args:
            operation: Name of the operation (e.g., "created", "deleted")
            todo: The Todo that was operated on

        Returns:
            Confirmation message including todo details
        """
        return f"Todo {operation} successfully!\nID: {todo.id} | Title: {todo.title}"

    def format_error_message(self, error: str) -> str:
        """Format error for display.

        Args:
            error: The error message to format

        Returns:
            Formatted error message for console display
        """
        return f"Error: {error}"

    def format_toggle_message(
        self,
        todo: Todo,
        previous_status: bool,
        new_status: bool
    ) -> str:
        """Format toggle operation confirmation.

        Args:
            todo: The toggled Todo
            previous_status: Completion status before toggle
            new_status: Completion status after toggle

        Returns:
            Confirmation message showing status transition
        """
        prev = "[x]" if previous_status else "[ ]"
        new = "[x]" if new_status else "[ ]"
        status_word = "complete" if new_status else "incomplete"

        return (
            f"Status changed: {prev} -> {new}\n"
            f'Todo "{todo.title}" marked as {status_word}.'
        )
