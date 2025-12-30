# Skill: GetTodoById

**Category**: Supporting
**Version**: 1.0.0
**Created**: 2025-12-29

---

## Overview

Retrieves a single todo by its ID for viewing or validation purposes.

## Interface

```python
def execute(id: int) -> OperationResult:
    """
    Retrieve a single todo by ID.

    Args:
        id: The todo ID to retrieve (positive integer)

    Returns:
        OperationResult containing the Todo object or error
    """
```

## Inputs

| Parameter | Type | Required | Default | Constraints |
|-----------|------|----------|---------|-------------|
| `id` | `int` | Yes | - | Positive integer |

## Output

```python
# Found
OperationResult(
    success=True,
    message="Todo found",
    data=Todo(id=1, title="...", ...),
    error_code=None
)

# Not found
OperationResult(
    success=False,
    message="Todo with ID 5 not found",
    data=None,
    error_code="NOT_FOUND"
)
```

## Validation Rules

1. **ID**:
   - Must be a positive integer (> 0)

## Error Codes

| Code | Condition | Message |
|------|-----------|---------|
| `VALIDATION_ERROR` | ID not positive | "ID must be a positive integer" |
| `NOT_FOUND` | ID doesn't exist | "Todo with ID {id} not found" |

## Side Effects

**None** - Read-only operation.

## Idempotency

**Yes** - Same input returns same result (given same data state).

## Example Usage

```python
# Found
result = get_todo_by_id.execute(1)
# result.success == True
# result.data.id == 1
# result.data.title == "Some task"

# Not found
result = get_todo_by_id.execute(999)
# result.success == False
# result.error_code == "NOT_FOUND"

# Invalid ID
result = get_todo_by_id.execute(0)
# result.success == False
# result.error_code == "VALIDATION_ERROR"
```

## Dependencies

- `TodoRepository` (injected)

## Usage by Other Skills

This skill is commonly used by:
- `UpdateTodo` - to verify todo exists before updating
- `ToggleCompletion` - to get current state
- `DeleteTodo` - to verify existence (optional)

## Test Cases

| ID | Scenario | Input | Expected |
|----|----------|-------|----------|
| GB-001 | Get existing todo | `(1)` after add | Success, todo returned |
| GB-002 | Get non-existent | `(999)` | Fail, NOT_FOUND |
| GB-003 | Get with ID 0 | `(0)` | Fail, VALIDATION_ERROR |
| GB-004 | Get with negative ID | `(-1)` | Fail, VALIDATION_ERROR |
| GB-005 | Get from empty store | `(1)` | Fail, NOT_FOUND |
| GB-006 | Get after delete | `(1)` after delete | Fail, NOT_FOUND |
| GB-007 | Get returns full object | `(1)` | All fields populated |
