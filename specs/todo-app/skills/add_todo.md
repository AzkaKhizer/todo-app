# Skill: AddTodo

**Category**: Core
**Version**: 1.0.0
**Created**: 2025-12-29

---

## Overview

Creates a new todo item and adds it to the in-memory store.

## Interface

```python
def execute(title: str, description: str = "") -> OperationResult:
    """
    Create a new todo item.

    Args:
        title: The todo title (required, 1-100 chars)
        description: Optional description (0-500 chars, default: "")

    Returns:
        OperationResult containing the created Todo object
    """
```

## Inputs

| Parameter | Type | Required | Default | Constraints |
|-----------|------|----------|---------|-------------|
| `title` | `str` | Yes | - | Non-empty, 1-100 characters |
| `description` | `str` | No | `""` | 0-500 characters |

## Output

```python
OperationResult(
    success=True,
    message="Todo created successfully",
    data=Todo(id=1, title="...", description="...", completed=False, ...),
    error_code=None
)
```

## Validation Rules

1. **Title**:
   - Must not be empty or whitespace-only
   - Must not exceed 100 characters
   - Leading/trailing whitespace is trimmed

2. **Description**:
   - May be empty
   - Must not exceed 500 characters

## Error Codes

| Code | Condition | Message |
|------|-----------|---------|
| `VALIDATION_ERROR` | Title is empty | "Title cannot be empty" |
| `VALIDATION_ERROR` | Title too long | "Title exceeds 100 characters" |
| `VALIDATION_ERROR` | Description too long | "Description exceeds 500 characters" |
| `STORAGE_ERROR` | Repository failure | "Failed to save todo" |

## Side Effects

- Adds new entry to `TodoRepository`
- Generates new unique ID
- Sets `created_at` and `updated_at` timestamps

## Idempotency

**No** - Each call creates a new todo with a unique ID.

## Example Usage

```python
# Success case
result = add_todo.execute("Buy groceries", "Milk, eggs, bread")
# result.success == True
# result.data.id == 1
# result.data.title == "Buy groceries"

# Validation error
result = add_todo.execute("")
# result.success == False
# result.error_code == "VALIDATION_ERROR"
# result.message == "Title cannot be empty"
```

## Dependencies

- `TodoRepository` (injected)
- `ValidateInput` skill (optional, for pre-validation)

## Test Cases

| ID | Scenario | Input | Expected |
|----|----------|-------|----------|
| AT-001 | Valid title only | `("Task 1", "")` | Success, todo created |
| AT-002 | Valid title + description | `("Task", "Details")` | Success, todo created |
| AT-003 | Empty title | `("", "")` | Fail, VALIDATION_ERROR |
| AT-004 | Whitespace title | `("   ", "")` | Fail, VALIDATION_ERROR |
| AT-005 | Title at max length | `("a"*100, "")` | Success |
| AT-006 | Title over max | `("a"*101, "")` | Fail, VALIDATION_ERROR |
| AT-007 | Description at max | `("Task", "a"*500)` | Success |
| AT-008 | Description over max | `("Task", "a"*501)` | Fail, VALIDATION_ERROR |
