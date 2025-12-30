"""
ConsoleUI - Console user interface for the Todo application.

Handles all user interaction through the console.
Routes operations through TodoManager, never contains business logic.
"""
from src.subagents.todo_manager import TodoManager


class ConsoleUI:
    """Console user interface for the Todo application.

    Handles menu display, input collection, and result formatting.
    All business logic is delegated to TodoManager.

    Attributes:
        _todo_manager: The TodoManager instance for operations
    """

    MENU = """
========================================
         Todo Application
========================================
  1. Add Todo
  2. View Todos
  3. Update Todo
  4. Delete Todo
  5. Toggle Completion
  6. Exit
========================================
"""

    def __init__(self, todo_manager: TodoManager) -> None:
        """Initialize with TodoManager dependency.

        Args:
            todo_manager: TodoManager instance for todo operations
        """
        self._todo_manager = todo_manager

    def display_menu(self) -> None:
        """Show numbered menu options."""
        print(self.MENU)

    def get_user_choice(self) -> str:
        """Read and return user selection.

        Returns:
            The user's input string (stripped of whitespace)
        """
        return input("Enter choice (1-6): ").strip()

    def get_title_input(self) -> str:
        """Prompt for title.

        Returns:
            The user's title input (not stripped - let validation handle it)
        """
        return input("Enter title: ")

    def get_description_input(self) -> str:
        """Prompt for optional description.

        Returns:
            The user's description input, or empty string if skipped
        """
        return input("Enter description (optional, press Enter to skip): ")

    def get_id_input(self) -> int | None:
        """Prompt for todo ID.

        Returns:
            The parsed integer ID, or None if input is invalid
        """
        raw = input("Enter todo ID: ").strip()
        try:
            return int(raw)
        except ValueError:
            return None

    def display_result(self, message: str) -> None:
        """Print result to console.

        Args:
            message: The message to display
        """
        print(f"\n{message}\n")

    def display_error(self, error: str) -> None:
        """Print error message.

        Args:
            error: The error message to display
        """
        print(f"\nError: {error}\n")

    def display_todos(self, formatted: str) -> None:
        """Print todo list.

        Args:
            formatted: The formatted todo list string
        """
        print(f"\n{formatted}\n")

    def handle_add(self) -> None:
        """Handle the Add Todo operation."""
        title = self.get_title_input()
        description = self.get_description_input()

        result = self._todo_manager.create_todo(title, description)

        if result.success:
            message = self._todo_manager.format_agent.format_success_message(
                "created", result.data
            )
            self.display_result(message)
        else:
            self.display_error(result.error)

    def handle_view(self) -> None:
        """Handle the View Todos operation."""
        result = self._todo_manager.list_todos()
        self.display_todos(result.data)

    def handle_update(self) -> None:
        """Handle the Update Todo operation."""
        id_input = self.get_id_input()

        if id_input is None:
            self.display_error("ID must be a number. Please enter a valid integer.")
            return

        print("Enter new values (press Enter to keep current):")
        title_input = input("Enter new title (Enter to keep current): ")
        desc_input = input("Enter new description (Enter to keep current): ")

        # Convert empty strings to None (keep current)
        title = title_input if title_input else None
        description = desc_input if desc_input else None

        # If both are None, inform user and return
        if title is None and description is None:
            self.display_result("No changes made.")
            return

        result = self._todo_manager.update_todo(id_input, title, description)

        if result.success:
            message = self._todo_manager.format_agent.format_success_message(
                "updated", result.data
            )
            self.display_result(message)
        else:
            self.display_error(result.error)

    def handle_delete(self) -> None:
        """Handle the Delete Todo operation."""
        id_input = self.get_id_input()

        if id_input is None:
            self.display_error("ID must be a number. Please enter a valid integer.")
            return

        result = self._todo_manager.delete_todo(id_input)

        if result.success:
            message = f"Todo deleted successfully!\nDeleted: {result.data.title}"
            self.display_result(message)
        else:
            self.display_error(result.error)

    def handle_toggle(self) -> None:
        """Handle the Toggle Completion operation."""
        id_input = self.get_id_input()

        if id_input is None:
            self.display_error("ID must be a number. Please enter a valid integer.")
            return

        result = self._todo_manager.toggle_todo(id_input)

        if result.success:
            message = self._todo_manager.format_agent.format_toggle_message(
                result.todo, result.previous_status, result.new_status
            )
            self.display_result(message)
        else:
            self.display_error(result.error)

    def run(self) -> None:
        """Run the main menu loop.

        Displays menu and handles user choices until exit.
        """
        print("\nWelcome to Todo Application!")

        while True:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == "1":
                self.handle_add()
            elif choice == "2":
                self.handle_view()
            elif choice == "3":
                self.handle_update()
            elif choice == "4":
                self.handle_delete()
            elif choice == "5":
                self.handle_toggle()
            elif choice == "6":
                print("\nGoodbye!\n")
                break
            else:
                print("\nInvalid choice. Please enter a number between 1 and 6.\n")
