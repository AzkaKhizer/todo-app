# Skill: ValidateInput

**Category**: Supporting
**Version**: 1.0.0
**Created**: 2025-12-29

---

## Overview

Validates input data against predefined schema rules before processing.

## Interface

```python
def execute(data: dict, schema: str) -> OperationResult:
    """
    Validate input data against a schema.

    Args:
        data: Dictionary containing input fields to validate
        schema: Schema name - "todo_create", "todo_update", or "todo_id"

    Returns:
        OperationResult indicating validation success or failure with details
    """
```

## Inputs

| Parameter | Type | Required | Default | Constraints |
|-----------|------|----------|---------|-------------|
| `data` | `dict` | Yes | - | Dictionary with fields to validate |
| `schema` | `str` | Yes | - | One of: "todo_create", "todo_update", "todo_id" |

## Output

```python
# Valid
OperationResult(
    success=True,
    message="Validation passed",
    data={"validated": True, "fields": ["title", "description"]},
    error_code=None
)

# Invalid
OperationResult(
    success=False,
    message="Title cannot be empty",
    data={"field": "title", "rule": "non_empty"},
    error_code="VALIDATION_ERROR"
)
```

## Schemas

### todo_create

| Field | Required | Rules |
|-------|----------|-------|
| `title` | Yes | Non-empty, max 100 chars |
| `description` | No | Max 500 chars |

### todo_update

| Field | Required | Rules |
|-------|----------|-------|
| `id` | Yes | Positive integer |
| `title` | No* | Non-empty if provided, max 100 chars |
| `description` | No* | Max 500 chars |

*At least one of title or description must be provided.

### todo_id

| Field | Required | Rules |
|-------|----------|-------|
| `id` | Yes | Positive integer |

## Error Codes

| Code | Condition | Message |
|------|-----------|---------|
| `UNKNOWN_SCHEMA` | Invalid schema name | "Unknown schema: {schema}" |
| `VALIDATION_ERROR` | Field validation failed | Specific message per rule |

## Validation Error Messages

| Rule | Message |
|------|---------|
| `required` | "{field} is required" |
| `non_empty` | "{field} cannot be empty" |
| `max_length` | "{field} exceeds {n} characters" |
| `positive_integer` | "{field} must be a positive integer" |
| `at_least_one` | "At least one of {fields} must be provided" |

## Side Effects

**None** - Pure validation, no state changes.

## Idempotency

**Yes** - Same input always produces same result.

## Example Usage

```python
# Valid create
result = validate_input.execute(
    {"title": "Buy milk", "description": "From store"},
    "todo_create"
)
# result.success == True

# Invalid create - empty title
result = validate_input.execute(
    {"title": "", "description": ""},
    "todo_create"
)
# result.success == False
# result.error_code == "VALIDATION_ERROR"
# result.message == "title cannot be empty"

# Valid ID
result = validate_input.execute(
    {"id": 1},
    "todo_id"
)
# result.success == True

# Unknown schema
result = validate_input.execute(
    {"foo": "bar"},
    "unknown"
)
# result.success == False
# result.error_code == "UNKNOWN_SCHEMA"
```

## Dependencies

None - standalone utility skill.

## Test Cases

| ID | Scenario | Input | Expected |
|----|----------|-------|----------|
| VI-001 | Valid todo_create | `({"title": "X"}, "todo_create")` | Success |
| VI-002 | Empty title | `({"title": ""}, "todo_create")` | Fail |
| VI-003 | Missing title | `({}, "todo_create")` | Fail |
| VI-004 | Title too long | `({"title": "a"*101}, ...)` | Fail |
| VI-005 | Description too long | `({"title": "X", "description": "a"*501}, ...)` | Fail |
| VI-006 | Valid todo_update | `({"id": 1, "title": "X"}, "todo_update")` | Success |
| VI-007 | Update no fields | `({"id": 1}, "todo_update")` | Fail |
| VI-008 | Valid todo_id | `({"id": 1}, "todo_id")` | Success |
| VI-009 | Invalid ID (zero) | `({"id": 0}, "todo_id")` | Fail |
| VI-010 | Unknown schema | `({}, "foo")` | Fail, UNKNOWN_SCHEMA |
