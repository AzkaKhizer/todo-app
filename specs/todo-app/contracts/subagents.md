# Subagent Contracts: Phase I Todo Application

**Date**: 2025-12-29
**Status**: Complete
**Related**: [plan.md](../plan.md), [skills.md](./skills.md)

---

## Overview

Subagents are orchestration components that coordinate Skills and manage application state. Each subagent:
- Has a single, well-defined responsibility
- Coordinates between layers without implementing business logic
- Handles errors gracefully
- Returns structured results

---

## StateManager

### Responsibility
Manage in-memory todo storage and ID generation.

### Interface

```python
class StateManager:
    """Single source of truth for todo state."""

    def get_all(self) -> list[Todo]:
        """Return all todos sorted by ID."""

    def get_by_id(self, id: int) -> Todo | None:
        """Get todo by ID, or None if not found."""

    def add(self, todo: Todo) -> None:
        """Store a todo in state."""

    def update(self, todo: Todo) -> None:
        """Replace todo with same ID."""

    def delete(self, id: int) -> Todo | None:
        """Remove and return todo by ID."""

    def exists(self, id: int) -> bool:
        """Check if todo with ID exists."""

    def generate_id(self) -> int:
        """Generate and return next available ID."""

    def count(self) -> int:
        """Return number of todos."""
```

### Contract

| Aspect | Specification |
|--------|---------------|
| State | Dict[int, Todo] + int counter |
| Thread Safety | Not required (single-user) |
| Persistence | None (in-memory only) |
| ID Generation | Incrementing integers starting at 1 |

---

## ValidationAgent

### Responsibility
Validate user inputs and return structured validation results.

### Interface

```python
class ValidationAgent:
    """Centralized input validation."""

    def validate_title(self, title: str | None) -> ValidationResult:
        """Validate todo title.

        Rules:
            - Required (not None)
            - Non-empty after trimming
            - Not whitespace-only
        """

    def validate_id(self, id: Any) -> ValidationResult:
        """Validate todo ID for operations.

        Rules:
            - Required (not None)
            - Integer type
            - Positive (> 0)
        """

    def validate_id_exists(
        self,
        id: int,
        state_manager: StateManager
    ) -> ValidationResult:
        """Validate ID exists in storage.

        Rules:
            - ID must exist in StateManager
        """

    def validate_create_input(
        self,
        title: str | None,
        description: str | None
    ) -> ValidationResult:
        """Validate input for creating a todo."""

    def validate_update_input(
        self,
        id: Any,
        title: str | None,
        description: str | None,
        state_manager: StateManager
    ) -> ValidationResult:
        """Validate input for updating a todo."""
```

### Contract

| Aspect | Specification |
|--------|---------------|
| Return Type | ValidationResult (never raises exceptions) |
| Error Collection | Multiple errors collected in single result |
| Error Format | User-friendly messages with guidance |
| State Access | Read-only via StateManager |

### Error Messages

| Validation | Error Message |
|------------|---------------|
| Title required | "Title is required" |
| Title empty | "Title cannot be empty" |
| Title whitespace | "Title cannot be only whitespace" |
| ID required | "ID is required" |
| ID type | "ID must be a number" |
| ID positive | "ID must be a positive number" |
| ID not found | "Todo with ID {id} not found" |

---

## FormatAgent

### Responsibility
Orchestrate todo formatting for display.

### Interface

```python
class FormatAgent:
    """Format todos for display output."""

    def format_single(self, todo: Todo) -> str:
        """Format a single todo for display."""

    def format_list(self, todos: list[Todo]) -> str:
        """Format todo list with header and rows."""

    def format_empty_message(self) -> str:
        """Return message for empty todo list."""

    def format_success_message(
        self,
        operation: str,
        todo: Todo
    ) -> str:
        """Format operation success confirmation."""

    def format_error_message(self, error: str) -> str:
        """Format error for display."""
```

### Contract

| Aspect | Specification |
|--------|---------------|
| Delegates To | FormatTodo skill |
| Output Format | Fixed-width columns, ASCII-safe |
| Status Display | [ ] incomplete, [x] complete |
| Terminal Width | Optimized for 80 characters |

---

## TodoManager

### Responsibility
Orchestrate all CRUD operations by coordinating Skills and other Subagents.

### Interface

```python
class TodoManager:
    """Main orchestrator for todo operations."""

    def __init__(
        self,
        state_manager: StateManager,
        validation_agent: ValidationAgent,
        format_agent: FormatAgent
    ):
        """Initialize with dependencies."""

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
        """

    def delete_todo(self, id: int) -> OperationResult:
        """Delete a todo by ID.

        Flow:
            1. ValidationAgent validates ID format
            2. ValidationAgent validates ID exists
            3. StateManager deletes Todo
            4. Return OperationResult with deleted Todo
        """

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
        """

    def toggle_todo(self, id: int) -> ToggleResult:
        """Toggle completion status of a todo.

        Flow:
            1. ValidationAgent validates ID
            2. StateManager retrieves Todo
            3. ToggleCompletion skill creates toggled Todo
            4. StateManager stores updated Todo
            5. Return ToggleResult with status transition
        """

    def list_todos(self) -> OperationResult:
        """Get all todos for display.

        Flow:
            1. StateManager retrieves all todos
            2. FormatAgent formats list
            3. Return OperationResult with formatted string
        """
```

### Contract

| Aspect | Specification |
|--------|---------------|
| Dependencies | StateManager, ValidationAgent, FormatAgent |
| Skills Used | AddTodo, DeleteTodo, UpdateTodo, ToggleCompletion |
| Return Types | OperationResult or ToggleResult |
| Error Handling | Returns failure result, never raises |

---

## Subagent Dependencies

```text
┌─────────────────────────────────────────────────────────────────┐
│                         UI Layer                                 │
│                        (Console)                                 │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│                       TodoManager                                │
│                     (Orchestrator)                               │
│                                                                  │
│    ┌──────────────┬────────────────┬─────────────────┐          │
│    ▼              ▼                ▼                 ▼          │
│ ValidationAgent  StateManager  FormatAgent       Skills         │
│    │                │              │                 │          │
│    │                │              │                 │          │
│    └────────────────┼──────────────┘                 │          │
│                     │                                │          │
│         (state)     │                    (business)  │          │
└─────────────────────┴────────────────────────────────┴──────────┘
```

---

## Interaction Patterns

### Create Todo Flow

```text
UI ──► TodoManager.create_todo(title, desc)
         │
         ├──► ValidationAgent.validate_title(title)
         │         └──► ValidationResult
         │
         ├──► StateManager.generate_id()
         │         └──► int (new ID)
         │
         ├──► AddTodo skill(id, title, desc)
         │         └──► Todo
         │
         ├──► StateManager.add(todo)
         │
         └──► OperationResult.ok(todo)
```

### Toggle Todo Flow

```text
UI ──► TodoManager.toggle_todo(id)
         │
         ├──► ValidationAgent.validate_id(id)
         │         └──► ValidationResult
         │
         ├──► StateManager.get_by_id(id)
         │         └──► Todo | None
         │
         ├──► ToggleCompletion skill(todo)
         │         └──► Todo (toggled)
         │
         ├──► StateManager.update(todo)
         │
         └──► ToggleResult.ok(todo, old_status, new_status)
```

---

## Error Handling Contract

All subagents follow these error handling rules:

1. **Never raise exceptions** for expected errors
2. **Return structured results** with error details
3. **Provide user-friendly messages** with guidance
4. **Allow retry** for recoverable errors
5. **Log internal errors** (future phase)

| Subagent | Error Response |
|----------|----------------|
| StateManager | Returns None for not found |
| ValidationAgent | Returns ValidationResult.failure() |
| FormatAgent | Returns error message string |
| TodoManager | Returns OperationResult.fail() or ToggleResult.fail() |
