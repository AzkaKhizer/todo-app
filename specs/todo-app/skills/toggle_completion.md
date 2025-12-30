# Skill: ToggleCompletion

**Category**: Core
**Version**: 1.0.0
**Created**: 2025-12-29

---

## Overview

Toggles the completed status of a todo item (complete <-> incomplete).

## Interface

```python
def execute(id: int) -> OperationResult:
    """
    Toggle the completion status of a todo.

    Args:
        id: The todo ID to toggle (positive integer)

    Returns:
        OperationResult containing the updated Todo object
    """
```

## Inputs

| Parameter | Type | Required | Default | Constraints |
|-----------|------|----------|---------|-------------|
| `id` | `int` | Yes | - | Positive integer, must exist |

## Output

```python
# Toggled to complete
OperationResult(
    success=True,
    message="Todo marked as complete",
    data=Todo(id=1, completed=True, ...),
    error_code=None
)

# Toggled to incomplete
OperationResult(
    success=True,
    message="Todo marked as incomplete",
    data=Todo(id=1, completed=False, ...),
    error_code=None
)
```

## Validation Rules

1. **ID**:
   - Must be a positive integer
   - Must exist in the repository

## Error Codes

| Code | Condition | Message |
|------|-----------|---------|
| `VALIDATION_ERROR` | ID not positive | "ID must be a positive integer" |
| `NOT_FOUND` | ID doesn't exist | "Todo with ID {id} not found" |

## Side Effects

- Updates `completed` field in `TodoRepository`
- Updates `updated_at` timestamp

## Idempotency

**No** - Each call toggles the state (True -> False -> True...).

## Example Usage

```python
# Toggle incomplete -> complete
result = toggle_completion.execute(1)
# result.success == True
# result.data.completed == True
# result.message == "Todo marked as complete"

# Toggle again complete -> incomplete
result = toggle_completion.execute(1)
# result.success == True
# result.data.completed == False
# result.message == "Todo marked as incomplete"

# Non-existent todo
result = toggle_completion.execute(999)
# result.success == False
# result.error_code == "NOT_FOUND"
```

## Dependencies

- `TodoRepository` (injected)
- `GetTodoById` skill (to fetch current state)

## Test Cases

| ID | Scenario | Input | Expected |
|----|----------|-------|----------|
| TC-001 | Toggle pending to complete | `(1)` where completed=False | Success, completed=True |
| TC-002 | Toggle complete to pending | `(1)` where completed=True | Success, completed=False |
| TC-003 | Toggle twice returns original | `(1)` twice | completed same as start |
| TC-004 | Non-existent ID | `(999)` | Fail, NOT_FOUND |
| TC-005 | Invalid ID (zero) | `(0)` | Fail, VALIDATION_ERROR |
| TC-006 | Invalid ID (negative) | `(-1)` | Fail, VALIDATION_ERROR |
| TC-007 | Verify updated_at changes | `(1)` | updated_at > previous |
| TC-008 | Message reflects new state | `(1)` | Message matches new completed value |
