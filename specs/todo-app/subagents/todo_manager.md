# Subagent: TodoManager

**Type**: Core Business Logic
**Version**: 1.0.0
**Created**: 2025-12-29

---

## Overview

The TodoManager is the core subagent responsible for orchestrating all Todo CRUD operations. It acts as the central coordinator for business logic, delegating to individual skills while managing state consistency and error handling.

## Purpose

- Orchestrate Todo business logic operations
- Manage state consistency across operations
- Handle error recovery and transaction semantics
- Provide unified interface for all Todo operations

## Interface

```python
class TodoManager:
    def __init__(self, repository: TodoRepository):
        self._repository = repository

    def create(self, command: CreateCommand) -> OperationResult:
        """Create a new todo."""
        ...

    def delete(self, command: DeleteCommand) -> OperationResult:
        """Delete a todo by ID."""
        ...

    def update(self, command: UpdateCommand) -> OperationResult:
        """Update an existing todo."""
        ...

    def list(self, command: ListCommand) -> OperationResult:
        """List todos with optional filter."""
        ...

    def toggle(self, command: ToggleCommand) -> OperationResult:
        """Toggle todo completion status."""
        ...

    def get(self, command: ViewCommand) -> OperationResult:
        """Get a single todo by ID."""
        ...
```

## Skills Used

| Skill | Used For |
|-------|----------|
| `AddTodo` | Creating new todos |
| `DeleteTodo` | Removing todos |
| `UpdateTodo` | Modifying todos |
| `ViewTodos` | Listing all todos |
| `ToggleCompletion` | Toggling status |
| `GetTodoById` | Retrieving single todo |
| `ValidateInput` | Pre-validating inputs |

## Input/Output

### Input
- Command objects dispatched from `ApplicationController`
- Commands: `CreateCommand`, `DeleteCommand`, `UpdateCommand`, `ListCommand`, `ToggleCommand`, `ViewCommand`

### Output
- `OperationResult` with operation outcome
- Contains success status, message, data, and error code

## Dependencies

| Dependency | Type | Purpose |
|------------|------|---------|
| `TodoRepository` | Injected | Data persistence layer |

## State Management

```
TodoManager
    │
    ├── Holds reference to TodoRepository
    │
    ├── Ensures atomic operations
    │   └── Each command completes fully or fails completely
    │
    └── Handles error recovery
        └── Logs errors, provides meaningful feedback
```

## Error Handling Strategy

1. **Pre-validation**: Validate inputs before processing
2. **Skill delegation**: Let skills handle domain-specific validation
3. **Error translation**: Convert technical errors to user-friendly messages
4. **Logging**: Record operations for debugging

## Operation Flow

### Create Operation

```
CreateCommand
    │
    ▼
ValidateInput("todo_create")
    │
    ├── Fail → return VALIDATION_ERROR
    │
    ▼
AddTodo.execute(title, description)
    │
    ├── Fail → return error
    │
    ▼
return OperationResult(success, todo)
```

### Update Operation

```
UpdateCommand
    │
    ▼
ValidateInput("todo_update")
    │
    ├── Fail → return VALIDATION_ERROR
    │
    ▼
GetTodoById.execute(id)
    │
    ├── Fail → return NOT_FOUND
    │
    ▼
UpdateTodo.execute(id, title, description)
    │
    ▼
return OperationResult(success, updated_todo)
```

## Example Usage

```python
# Initialize
repository = InMemoryTodoRepository()
manager = TodoManager(repository)

# Create
result = manager.create(CreateCommand("Buy milk", "From store"))
# result.success == True
# result.data.id == 1

# List
result = manager.list(ListCommand("pending"))
# result.data == [Todo(...)]

# Toggle
result = manager.toggle(ToggleCommand(1))
# result.data.completed == True

# Delete
result = manager.delete(DeleteCommand(1))
# result.success == True
```

## Test Cases

| ID | Scenario | Input | Expected |
|----|----------|-------|----------|
| TM-001 | Create valid todo | CreateCommand("Task") | Success |
| TM-002 | Create invalid todo | CreateCommand("") | Fail |
| TM-003 | Delete existing | DeleteCommand(1) | Success |
| TM-004 | Delete non-existent | DeleteCommand(999) | Fail, NOT_FOUND |
| TM-005 | Update existing | UpdateCommand(1, "New") | Success |
| TM-006 | Update non-existent | UpdateCommand(999, "X") | Fail |
| TM-007 | List all | ListCommand("all") | All todos |
| TM-008 | List filtered | ListCommand("completed") | Filtered list |
| TM-009 | Toggle existing | ToggleCommand(1) | Success, toggled |
| TM-010 | Get existing | ViewCommand(1) | Success, todo |
| TM-011 | Operations isolated | Multiple operations | No side effects |

## Extensibility

- Add new commands by adding new methods
- Skills can be swapped without changing interface
- Repository can be replaced (file, database)
