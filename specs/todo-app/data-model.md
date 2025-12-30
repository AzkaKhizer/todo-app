# Data Model: Phase I Todo Application

**Date**: 2025-12-29
**Status**: Complete
**Related**: [plan.md](./plan.md), [research.md](./research.md)

---

## Core Entities

### Todo

The primary domain entity representing a task item.

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Todo:
    """Immutable Todo domain entity."""
    id: int                    # Unique identifier (positive integer)
    title: str                 # Task title (non-empty, required)
    description: str = ""      # Task description (optional, may be empty)
    completed: bool = False    # Completion status
```

#### Business Rules

| Field | Rule | Validation |
|-------|------|------------|
| `id` | Positive integer, immutable | `id > 0` |
| `title` | Non-empty after trimming whitespace | `title.strip() != ""` |
| `description` | Optional, empty string allowed | No validation required |
| `completed` | Boolean, default False | Type check only |

#### Notes
- Timestamps (created_at, updated_at) deferred to future phases per Constitution
- Character limits deferred to future phases (spec assumption: unlimited in Phase I)
- Immutable via `frozen=True` per Constitution VI

---

## Result Types

### ValidationResult

Outcome of input validation operations.

```python
from dataclasses import dataclass, field
from typing import Any

@dataclass
class ValidationResult:
    """Result of a validation operation."""
    is_valid: bool
    errors: list[str] = field(default_factory=list)
    validated_data: Any = None

    @classmethod
    def success(cls, data: Any = None) -> "ValidationResult":
        """Create a successful validation result."""
        return cls(is_valid=True, errors=[], validated_data=data)

    @classmethod
    def failure(cls, *errors: str) -> "ValidationResult":
        """Create a failed validation result with errors."""
        return cls(is_valid=False, errors=list(errors))
```

#### Invariants
- If `is_valid == True`, then `errors` is empty
- If `is_valid == False`, then `errors` has at least one message

---

### OperationResult

Generic outcome of CRUD operations.

```python
from dataclasses import dataclass
from typing import Any

@dataclass
class OperationResult:
    """Result of a CRUD operation."""
    success: bool
    data: Any = None
    error: str | None = None

    @classmethod
    def ok(cls, data: Any) -> "OperationResult":
        """Create a successful operation result."""
        return cls(success=True, data=data)

    @classmethod
    def fail(cls, error: str) -> "OperationResult":
        """Create a failed operation result."""
        return cls(success=False, error=error)
```

---

### ToggleResult

Specialized result for toggle operations with status transition.

```python
from dataclasses import dataclass

@dataclass
class ToggleResult:
    """Result of a toggle operation with status transition info."""
    success: bool
    todo: "Todo | None" = None
    previous_status: bool | None = None
    new_status: bool | None = None
    error: str | None = None

    @classmethod
    def ok(cls, todo: "Todo", previous: bool, new: bool) -> "ToggleResult":
        return cls(success=True, todo=todo, previous_status=previous, new_status=new)

    @classmethod
    def fail(cls, error: str) -> "ToggleResult":
        return cls(success=False, error=error)
```

---

## State Management

### TodoState

Internal state structure managed by StateManager.

```python
from typing import Dict, List

class TodoState:
    """Internal state for the todo application."""

    def __init__(self):
        self._todos: Dict[int, Todo] = {}
        self._next_id: int = 1

    def get_all(self) -> List[Todo]:
        """Return all todos sorted by ID."""
        return sorted(self._todos.values(), key=lambda t: t.id)

    def get_by_id(self, id: int) -> Todo | None:
        """Get todo by ID, or None if not found."""
        return self._todos.get(id)

    def add(self, todo: Todo) -> None:
        """Store a todo in state."""
        self._todos[todo.id] = todo

    def update(self, todo: Todo) -> None:
        """Replace todo with same ID."""
        self._todos[todo.id] = todo

    def delete(self, id: int) -> Todo | None:
        """Remove and return todo by ID."""
        return self._todos.pop(id, None)

    def exists(self, id: int) -> bool:
        """Check if todo with ID exists."""
        return id in self._todos

    def generate_id(self) -> int:
        """Generate and return next available ID."""
        current = self._next_id
        self._next_id += 1
        return current

    def count(self) -> int:
        """Return number of todos."""
        return len(self._todos)
```

---

## Validation Rules

### Title Validation

| Rule | Check | Error Message |
|------|-------|---------------|
| Required | `title is not None` | "Title is required" |
| Non-empty | `len(title) > 0` | "Title cannot be empty" |
| Non-whitespace | `title.strip() != ""` | "Title cannot be only whitespace" |

### ID Validation (for operations)

| Rule | Check | Error Message |
|------|-------|---------------|
| Required | `id is not None` | "ID is required" |
| Integer type | `isinstance(id, int)` | "ID must be a number" |
| Positive | `id > 0` | "ID must be a positive number" |

### Existence Validation

| Rule | Check | Error Message |
|------|-------|---------------|
| Exists | `state.exists(id)` | f"Todo with ID {id} not found" |

---

## Entity Relationships

```text
┌─────────────────────────────────────────────────────────────┐
│                        TodoState                            │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  _todos: Dict[int, Todo]                              │  │
│  │    1 ──► Todo(id=1, title="...", ...)                │  │
│  │    2 ──► Todo(id=2, title="...", ...)                │  │
│  │    3 ──► Todo(id=3, title="...", ...)                │  │
│  └──────────────────────────────────────────────────────┘  │
│  _next_id: 4                                                │
└─────────────────────────────────────────────────────────────┘

Skills produce/consume:
  Todo ──────────► (immutable domain object)

Validation produces:
  ValidationResult ──► (validation outcome)

Operations produce:
  OperationResult ──► (CRUD outcome)
  ToggleResult    ──► (toggle with status transition)
```

---

## State Transitions

### Todo Lifecycle

```text
                    ┌─────────────┐
      create() ───► │  INCOMPLETE │ ◄─── toggle() (from complete)
                    │ completed=F │
                    └──────┬──────┘
                           │
                    toggle() │
                           ▼
                    ┌─────────────┐
                    │  COMPLETE   │
                    │ completed=T │
                    └──────┬──────┘
                           │
                    delete() │
                           ▼
                    ┌─────────────┐
                    │  (removed)  │
                    └─────────────┘
```

### Immutability Pattern

```text
Todo (frozen) ─── update(title) ───► new Todo (new title, same id/desc/status)
              └── update(desc)  ───► new Todo (new desc, same id/title/status)
              └── toggle()      ───► new Todo (flipped status, same id/title/desc)
```

---

## Example Data

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Todo:
    id: int
    title: str
    description: str = ""
    completed: bool = False

# Example instances
todos = [
    Todo(id=1, title="Buy groceries", description="Milk, eggs, bread", completed=False),
    Todo(id=2, title="Complete Phase I", description="Design skills and subagents", completed=True),
    Todo(id=3, title="Review code", description="", completed=False),
]
```
