"""
TodoManager subagent - Main orchestrator for all CRUD operations.

Coordinates Skills and other Subagents to implement todo operations.
Returns structured results, never raises exceptions for expected errors.
"""
from src.models.results import OperationResult, ToggleResult
from src.skills.add_todo import add_todo
from src.skills.update_todo import update_todo
from src.skills.toggle_todo import toggle_completion
from src.subagents.state_manager import StateManager
from src.subagents.validation_agent import ValidationAgent
from src.subagents.format_agent import FormatAgent


class TodoManager:
    """Main orchestrator for todo operations.

    Coordinates validation, state management, and formatting
    to implement all CRUD operations.

    Attributes:
        _state_manager: Manages todo storage and ID generation
        _validation_agent: Validates user inputs
        _format_agent: Formats output for display
    """

    def __init__(
        self,
        state_manager: StateManager,
        validation_agent: ValidationAgent,
        format_agent: FormatAgent
    ) -> None:
        """Initialize with dependencies.

        Args:
            state_manager: StateManager instance for state operations
            validation_agent: ValidationAgent instance for input validation
            format_agent: FormatAgent instance for output formatting
        """
        self._state_manager = state_manager
        self._validation_agent = validation_agent
        self._format_agent = format_agent

    def create_todo(
        self,
        title: str,
        description: str = ""
    ) -> OperationResult:
        """Create a new todo.

        Flow:
            1. ValidationAgent validates title
            2. StateManager generates ID
            3. AddTodo skill creates Todo
            4. StateManager stores Todo
            5. Return OperationResult with Todo

        Args:
            title: The title for the new todo
            description: Optional description (default empty)

        Returns:
            OperationResult.ok(todo) on success
            OperationResult.fail(error) on validation failure
        """
        # Validate input
        validation = self._validation_agent.validate_create_input(title, description)
        if not validation.is_valid:
            return OperationResult.fail(validation.errors[0])

        # Generate ID and create todo
        new_id = self._state_manager.generate_id()
        todo = add_todo(
            id=new_id,
            title=validation.validated_data["title"],
            description=validation.validated_data["description"]
        )

        # Store and return
        self._state_manager.add(todo)
        return OperationResult.ok(todo)

    def delete_todo(self, id: int) -> OperationResult:
        """Delete a todo by ID.

        Flow:
            1. ValidationAgent validates ID format
            2. ValidationAgent validates ID exists
            3. StateManager deletes Todo
            4. Return OperationResult with deleted Todo

        Args:
            id: The ID of the todo to delete

        Returns:
            OperationResult.ok(deleted_todo) on success
            OperationResult.fail(error) on validation failure
        """
        # Validate ID format
        id_validation = self._validation_agent.validate_id(id)
        if not id_validation.is_valid:
            return OperationResult.fail(id_validation.errors[0])

        # Validate ID exists
        exists_validation = self._validation_agent.validate_id_exists(
            id, self._state_manager
        )
        if not exists_validation.is_valid:
            return OperationResult.fail(exists_validation.errors[0])

        # Delete and return
        deleted_todo = self._state_manager.delete(id)
        return OperationResult.ok(deleted_todo)

    def update_todo(
        self,
        id: int,
        title: str | None = None,
        description: str | None = None
    ) -> OperationResult:
        """Update an existing todo.

        Flow:
            1. ValidationAgent validates ID and fields
            2. StateManager retrieves existing Todo
            3. UpdateTodo skill creates updated Todo
            4. StateManager stores updated Todo
            5. Return OperationResult with updated Todo

        Args:
            id: The ID of the todo to update
            title: New title (None to keep existing)
            description: New description (None to keep existing)

        Returns:
            OperationResult.ok(updated_todo) on success
            OperationResult.fail(error) on validation failure
        """
        # Validate all input
        validation = self._validation_agent.validate_update_input(
            id, title, description, self._state_manager
        )
        if not validation.is_valid:
            return OperationResult.fail(validation.errors[0])

        # Get existing todo
        existing_todo = self._state_manager.get_by_id(id)

        # Create updated todo using skill
        updated_todo = update_todo(
            todo=existing_todo,
            title=validation.validated_data["title"],
            description=validation.validated_data["description"]
        )

        # Store and return
        self._state_manager.update(updated_todo)
        return OperationResult.ok(updated_todo)

    def toggle_todo(self, id: int) -> ToggleResult:
        """Toggle completion status of a todo.

        Flow:
            1. ValidationAgent validates ID
            2. StateManager retrieves Todo
            3. ToggleCompletion skill creates toggled Todo
            4. StateManager stores updated Todo
            5. Return ToggleResult with status transition

        Args:
            id: The ID of the todo to toggle

        Returns:
            ToggleResult.ok(todo, previous, new) on success
            ToggleResult.fail(error) on validation failure
        """
        # Validate ID format
        id_validation = self._validation_agent.validate_id(id)
        if not id_validation.is_valid:
            return ToggleResult.fail(id_validation.errors[0])

        # Validate ID exists
        exists_validation = self._validation_agent.validate_id_exists(
            id, self._state_manager
        )
        if not exists_validation.is_valid:
            return ToggleResult.fail(exists_validation.errors[0])

        # Get existing todo
        existing_todo = self._state_manager.get_by_id(id)
        previous_status = existing_todo.completed

        # Toggle using skill
        toggled_todo = toggle_completion(existing_todo)
        new_status = toggled_todo.completed

        # Store and return
        self._state_manager.update(toggled_todo)
        return ToggleResult.ok(toggled_todo, previous_status, new_status)

    def list_todos(self) -> OperationResult:
        """Get all todos for display.

        Flow:
            1. StateManager retrieves all todos
            2. FormatAgent formats list
            3. Return OperationResult with formatted string

        Returns:
            OperationResult.ok(formatted_string) always succeeds
        """
        todos = self._state_manager.get_all()
        formatted = self._format_agent.format_list(todos)
        return OperationResult.ok(formatted)

    @property
    def format_agent(self) -> FormatAgent:
        """Access the format agent for message formatting.

        Returns:
            The FormatAgent instance
        """
        return self._format_agent
