# Skill: UpdateTodo

**Category**: Core
**Version**: 1.0.0
**Created**: 2025-12-29

---

## Overview

Updates the title and/or description of an existing todo item.

## Interface

```python
def execute(
    id: int,
    title: Optional[str] = None,
    description: Optional[str] = None
) -> OperationResult:
    """
    Update an existing todo item.

    Args:
        id: The todo ID to update (positive integer)
        title: New title (optional, 1-100 chars if provided)
        description: New description (optional, 0-500 chars)

    Returns:
        OperationResult containing the updated Todo object
    """
```

## Inputs

| Parameter | Type | Required | Default | Constraints |
|-----------|------|----------|---------|-------------|
| `id` | `int` | Yes | - | Positive integer, must exist |
| `title` | `Optional[str]` | No | `None` | Non-empty if provided, 1-100 chars |
| `description` | `Optional[str]` | No | `None` | 0-500 chars |

**Note**: At least one of `title` or `description` must be provided.

## Output

```python
OperationResult(
    success=True,
    message="Todo updated successfully",
    data=Todo(id=1, title="Updated", ...),
    error_code=None
)
```

## Validation Rules

1. **ID**:
   - Must be a positive integer
   - Must exist in the repository

2. **Title** (if provided):
   - Must not be empty or whitespace-only
   - Must not exceed 100 characters

3. **Description** (if provided):
   - May be empty string (to clear description)
   - Must not exceed 500 characters

4. **At least one field**:
   - Either title or description must be provided

## Error Codes

| Code | Condition | Message |
|------|-----------|---------|
| `VALIDATION_ERROR` | ID not positive | "ID must be a positive integer" |
| `NOT_FOUND` | ID doesn't exist | "Todo with ID {id} not found" |
| `VALIDATION_ERROR` | Title empty | "Title cannot be empty" |
| `VALIDATION_ERROR` | Title too long | "Title exceeds 100 characters" |
| `VALIDATION_ERROR` | Description too long | "Description exceeds 500 characters" |
| `NO_CHANGES` | No fields provided | "No changes specified" |

## Side Effects

- Updates entry in `TodoRepository`
- Updates `updated_at` timestamp

## Idempotency

**Yes** - Same input produces same state.

## Example Usage

```python
# Update title only
result = update_todo.execute(1, title="New Title")
# result.success == True
# result.data.title == "New Title"

# Update description only
result = update_todo.execute(1, description="New details")
# result.success == True
# result.data.description == "New details"

# Update both
result = update_todo.execute(1, title="New", description="Details")
# result.success == True

# Clear description
result = update_todo.execute(1, description="")
# result.success == True
# result.data.description == ""

# No changes specified
result = update_todo.execute(1)
# result.success == False
# result.error_code == "NO_CHANGES"
```

## Dependencies

- `TodoRepository` (injected)
- `GetTodoById` skill (to verify existence)

## Test Cases

| ID | Scenario | Input | Expected |
|----|----------|-------|----------|
| UT-001 | Update title only | `(1, title="New")` | Success, title updated |
| UT-002 | Update description only | `(1, description="New")` | Success, desc updated |
| UT-003 | Update both fields | `(1, "New", "Desc")` | Success, both updated |
| UT-004 | Clear description | `(1, description="")` | Success, desc empty |
| UT-005 | Non-existent ID | `(999, title="X")` | Fail, NOT_FOUND |
| UT-006 | No fields provided | `(1)` | Fail, NO_CHANGES |
| UT-007 | Empty title | `(1, title="")` | Fail, VALIDATION_ERROR |
| UT-008 | Title too long | `(1, title="a"*101)` | Fail, VALIDATION_ERROR |
| UT-009 | Verify updated_at changes | `(1, title="X")` | updated_at > previous |
