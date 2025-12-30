# Skill: DeleteTodo

**Category**: Core
**Version**: 1.0.0
**Created**: 2025-12-29

---

## Overview

Removes a todo item from the in-memory store by ID.

## Interface

```python
def execute(id: int) -> OperationResult:
    """
    Delete a todo item by ID.

    Args:
        id: The todo ID to delete (positive integer)

    Returns:
        OperationResult indicating success or failure
    """
```

## Inputs

| Parameter | Type | Required | Default | Constraints |
|-----------|------|----------|---------|-------------|
| `id` | `int` | Yes | - | Positive integer |

## Output

```python
# Success
OperationResult(
    success=True,
    message="Todo deleted successfully",
    data=None,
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
   - Must exist in the repository

## Error Codes

| Code | Condition | Message |
|------|-----------|---------|
| `VALIDATION_ERROR` | ID is not positive | "ID must be a positive integer" |
| `NOT_FOUND` | ID doesn't exist | "Todo with ID {id} not found" |

## Side Effects

- Removes entry from `TodoRepository`

## Idempotency

**Yes** - Deleting a non-existent ID returns the same result (NOT_FOUND).

## Example Usage

```python
# Success case
result = delete_todo.execute(1)
# result.success == True
# result.message == "Todo deleted successfully"

# Not found
result = delete_todo.execute(999)
# result.success == False
# result.error_code == "NOT_FOUND"

# Invalid ID
result = delete_todo.execute(-1)
# result.success == False
# result.error_code == "VALIDATION_ERROR"
```

## Dependencies

- `TodoRepository` (injected)

## Test Cases

| ID | Scenario | Input | Expected |
|----|----------|-------|----------|
| DT-001 | Delete existing todo | `(1)` after add | Success |
| DT-002 | Delete non-existent | `(999)` | Fail, NOT_FOUND |
| DT-003 | Delete with ID 0 | `(0)` | Fail, VALIDATION_ERROR |
| DT-004 | Delete with negative ID | `(-1)` | Fail, VALIDATION_ERROR |
| DT-005 | Delete same ID twice | `(1)` twice | First success, second NOT_FOUND |
| DT-006 | Delete from empty store | `(1)` | Fail, NOT_FOUND |
