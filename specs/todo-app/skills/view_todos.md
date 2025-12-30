# Skill: ViewTodos

**Category**: Core
**Version**: 1.0.0
**Created**: 2025-12-29

---

## Overview

Retrieves all todos from the in-memory store with optional filtering.

## Interface

```python
def execute(filter: str = "all") -> OperationResult:
    """
    Retrieve todos with optional filtering.

    Args:
        filter: Filter type - "all", "completed", or "pending"

    Returns:
        OperationResult containing list of Todo objects
    """
```

## Inputs

| Parameter | Type | Required | Default | Constraints |
|-----------|------|----------|---------|-------------|
| `filter` | `str` | No | `"all"` | One of: "all", "completed", "pending" |

## Output

```python
OperationResult(
    success=True,
    message="Found 3 todos",
    data=[Todo(...), Todo(...), Todo(...)],
    error_code=None
)

# Empty result
OperationResult(
    success=True,
    message="No todos found",
    data=[],
    error_code=None
)
```

## Filter Options

| Filter | Description |
|--------|-------------|
| `all` | Returns all todos regardless of status |
| `completed` | Returns only todos where `completed=True` |
| `pending` | Returns only todos where `completed=False` |

## Validation Rules

1. **Filter**:
   - Must be one of the valid enum values
   - Case-insensitive matching recommended

## Error Codes

| Code | Condition | Message |
|------|-----------|---------|
| `VALIDATION_ERROR` | Invalid filter value | "Invalid filter. Use: all, completed, pending" |

## Side Effects

**None** - Read-only operation.

## Idempotency

**Yes** - Same input returns same result (given same data state).

## Example Usage

```python
# Get all todos
result = view_todos.execute()
# result.success == True
# result.data == [Todo(...), Todo(...)]

# Get only completed
result = view_todos.execute("completed")
# result.data contains only todos where completed=True

# Get only pending
result = view_todos.execute("pending")
# result.data contains only todos where completed=False

# Invalid filter
result = view_todos.execute("invalid")
# result.success == False
# result.error_code == "VALIDATION_ERROR"
```

## Dependencies

- `TodoRepository` (injected)

## Test Cases

| ID | Scenario | Input | Expected |
|----|----------|-------|----------|
| VT-001 | Empty store, all | `("all")` | Success, empty list |
| VT-002 | With todos, all | `("all")` | Success, all todos |
| VT-003 | Filter completed | `("completed")` | Only completed todos |
| VT-004 | Filter pending | `("pending")` | Only pending todos |
| VT-005 | No completed exist | `("completed")` | Success, empty list |
| VT-006 | No pending exist | `("pending")` | Success, empty list |
| VT-007 | Invalid filter | `("invalid")` | Fail, VALIDATION_ERROR |
| VT-008 | Case insensitive | `("COMPLETED")` | Success (recommended) |
| VT-009 | Default filter | `()` | Same as "all" |

## Ordering

Todos are returned in the order they were created (by ID ascending).
