# Skills Contracts: Phase I Todo Application

**Date**: 2025-12-29
**Status**: Complete
**Related**: [plan.md](../plan.md), [data-model.md](../data-model.md)

---

## Overview

Skills are stateless, deterministic functions that perform atomic operations on the Todo domain. Each skill:
- Takes validated inputs only
- Returns structured results
- Has no side effects on external state
- Is independently testable

---

## AddTodo Skill

### Responsibility
Create a new Todo entity from validated input data.

### Signature

```python
def add_todo(id: int, title: str, description: str = "") -> Todo:
    """Create a new Todo entity.

    Args:
        id: Unique positive integer identifier (pre-assigned by StateManager)
        title: Non-empty task title (pre-validated)
        description: Optional task description

    Returns:
        Todo: New immutable Todo instance with completed=False

    Preconditions:
        - id > 0
        - title.strip() != ""

    Postconditions:
        - Returns Todo with given id, title, description
        - completed is False
    """
```

### Contract

| Aspect | Specification |
|--------|---------------|
| Input | id (int > 0), title (non-empty str), description (str) |
| Output | Todo instance |
| Side Effects | None |
| Idempotent | Yes (same inputs → same output) |

---

## DeleteTodo Skill

### Responsibility
Remove a Todo from a collection and return the removed item.

### Signature

```python
def delete_todo(todos: list[Todo], id: int) -> tuple[list[Todo], Todo | None]:
    """Remove a todo from the list by ID.

    Args:
        todos: Current list of todos
        id: ID of todo to remove

    Returns:
        Tuple of (new_list, removed_todo)
        - new_list: List without the deleted todo
        - removed_todo: The deleted Todo, or None if not found

    Preconditions:
        - id > 0

    Postconditions:
        - If found: new_list has len(todos) - 1 items
        - If not found: new_list == todos, removed_todo is None
    """
```

### Contract

| Aspect | Specification |
|--------|---------------|
| Input | todos (list[Todo]), id (int > 0) |
| Output | tuple[list[Todo], Todo \| None] |
| Side Effects | None (returns new list) |
| Idempotent | Yes |

---

## UpdateTodo Skill

### Responsibility
Create a new Todo with updated fields, preserving unchanged values.

### Signature

```python
def update_todo(
    todo: Todo,
    title: str | None = None,
    description: str | None = None
) -> Todo:
    """Create updated Todo with new field values.

    Args:
        todo: Existing Todo to update
        title: New title, or None to keep existing
        description: New description, or None to keep existing

    Returns:
        Todo: New Todo instance with updated fields

    Preconditions:
        - todo is valid Todo
        - If title provided: title.strip() != ""

    Postconditions:
        - Returns new Todo with same id and completed status
        - Updated fields reflect new values
        - Unchanged fields preserve original values
    """
```

### Contract

| Aspect | Specification |
|--------|---------------|
| Input | todo (Todo), title (str \| None), description (str \| None) |
| Output | Todo instance |
| Side Effects | None |
| Idempotent | Yes |
| Partial Update | Supports updating title only, description only, or both |

---

## ToggleCompletion Skill

### Responsibility
Invert the completion status of a Todo.

### Signature

```python
def toggle_completion(todo: Todo) -> Todo:
    """Create new Todo with inverted completion status.

    Args:
        todo: Existing Todo to toggle

    Returns:
        Todo: New Todo with flipped completed status

    Preconditions:
        - todo is valid Todo

    Postconditions:
        - Returns new Todo with completed = not todo.completed
        - All other fields unchanged
    """
```

### Contract

| Aspect | Specification |
|--------|---------------|
| Input | todo (Todo) |
| Output | Todo instance |
| Side Effects | None |
| Idempotent | No (toggle(toggle(x)) == x, but toggle(x) != x) |

---

## FormatTodo Skill

### Responsibility
Convert a Todo or list of Todos into formatted display strings.

### Signature

```python
def format_todo(todo: Todo) -> str:
    """Format a single todo for display.

    Args:
        todo: Todo to format

    Returns:
        str: Formatted string representation

    Format:
        "ID  | Status | Title                | Description"
        "1   | [ ]    | Buy groceries        | Milk, eggs"
        "2   | [x]    | Call mom             | -"
    """

def format_todo_list(todos: list[Todo]) -> str:
    """Format a list of todos with header.

    Args:
        todos: List of todos to format

    Returns:
        str: Complete formatted table with header

    Empty List:
        Returns: "No todos found."
    """
```

### Contract

| Aspect | Specification |
|--------|---------------|
| Input | todo (Todo) or todos (list[Todo]) |
| Output | str |
| Side Effects | None |
| Empty Handling | Returns "No todos found." for empty list |
| Status Indicator | [ ] for incomplete, [x] for complete |
| Description Empty | Shows "-" for empty description |

---

## Skill Dependencies

```text
                    ┌─────────────────────────────────────┐
                    │          Skills Layer               │
                    │                                     │
                    │  AddTodo ────────► Todo             │
                    │  DeleteTodo ─────► (list, Todo)     │
                    │  UpdateTodo ─────► Todo             │
                    │  ToggleCompletion ► Todo            │
                    │  FormatTodo ─────► str              │
                    │                                     │
                    └─────────────────────────────────────┘
                                    │
                                    │ (consumed by)
                                    ▼
                    ┌─────────────────────────────────────┐
                    │        Subagents Layer              │
                    │                                     │
                    │  TodoManager                        │
                    │  FormatAgent                        │
                    └─────────────────────────────────────┘
```

---

## Testing Contract

Each skill must be testable with these scenarios:

| Skill | Happy Path | Edge Cases |
|-------|------------|------------|
| AddTodo | Create with title+desc | Create with title only |
| DeleteTodo | Delete existing | Delete non-existent |
| UpdateTodo | Update title | Update none, update both |
| ToggleCompletion | Toggle incomplete→complete | Toggle complete→incomplete |
| FormatTodo | Format single, format list | Empty list, long content |
