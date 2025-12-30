# Subagent: ConsoleInterface

**Type**: I/O Layer
**Version**: 1.0.0
**Created**: 2025-12-29

---

## Overview

The ConsoleInterface subagent handles all console input/output operations, menu display, and user interaction. It provides a clean separation between the presentation layer and business logic.

## Purpose

- Display menus and prompts to the user
- Read and return user input
- Format and display operation results
- Handle output styling (colors, formatting)
- Provide consistent user experience

## Interface

```python
class ConsoleInterface:
    def __init__(self, manager: TodoManager):
        self._manager = manager

    def display_menu(self) -> None:
        """Display the main menu options."""
        ...

    def get_user_input(self, prompt: str = "> ") -> str:
        """Read input from the user."""
        ...

    def display_todos(self, todos: List[Todo]) -> None:
        """Display a list of todos in formatted output."""
        ...

    def display_todo(self, todo: Todo) -> None:
        """Display a single todo with full details."""
        ...

    def display_result(self, result: OperationResult) -> None:
        """Display operation result with appropriate styling."""
        ...

    def display_error(self, message: str) -> None:
        """Display an error message."""
        ...

    def display_help(self) -> None:
        """Display help information."""
        ...

    def confirm_action(self, message: str) -> bool:
        """Ask for yes/no confirmation."""
        ...

    def clear_screen(self) -> None:
        """Clear the console screen."""
        ...
```

## Skills Used

No direct skill usage. Interacts with `TodoManager` for operations.

## Input/Output

### Input
- Raw text from `stdin` via `input()` or equivalent
- User keyboard input

### Output
- Formatted text to `stdout`
- Error messages to `stderr`

## Dependencies

| Dependency | Type | Purpose |
|------------|------|---------|
| `TodoManager` | Injected | Execute todo operations |

## Display Formats

### Main Menu

```
╔════════════════════════════════════╗
║       TODO APPLICATION             ║
╠════════════════════════════════════╣
║  add <title> [desc] - Add todo     ║
║  list [filter]      - List todos   ║
║  view <id>          - View details ║
║  update <id> ...    - Update todo  ║
║  toggle <id>        - Toggle done  ║
║  delete <id>        - Delete todo  ║
║  help               - Show help    ║
║  exit               - Exit app     ║
╚════════════════════════════════════╝
>
```

### Todo List Format

```
ID  | Status | Title                | Created
----|--------|----------------------|------------
1   | [ ]    | Buy groceries        | 2025-12-29
2   | [x]    | Complete Phase I     | 2025-12-29
3   | [ ]    | Review code          | 2025-12-29

Total: 3 todos (1 completed, 2 pending)
```

### Single Todo Format

```
╔════════════════════════════════════╗
║  Todo #1                           ║
╠════════════════════════════════════╣
║  Title: Buy groceries              ║
║  Description: Milk, eggs, bread    ║
║  Status: Pending                   ║
║  Created: 2025-12-29 10:00:00      ║
║  Updated: 2025-12-29 10:00:00      ║
╚════════════════════════════════════╝
```

### Success Message

```
✓ Todo #1 created: 'Buy groceries'
```

### Error Message

```
✗ Error: Todo with ID 999 not found
```

## Operations

### display_menu()

Outputs the main menu with available commands.

### get_user_input(prompt)

```python
def get_user_input(self, prompt: str = "> ") -> str:
    """Read input, strip whitespace, return string."""
    try:
        return input(prompt).strip()
    except EOFError:
        return "exit"
    except KeyboardInterrupt:
        print()  # newline
        return "exit"
```

### display_todos(todos)

Formats and displays a list of todos in tabular format.

### display_result(result)

```python
def display_result(self, result: OperationResult) -> None:
    if result.success:
        print(f"✓ {result.message}")
    else:
        print(f"✗ Error: {result.message}", file=sys.stderr)
```

### confirm_action(message)

```python
def confirm_action(self, message: str) -> bool:
    response = input(f"{message} [y/N]: ").strip().lower()
    return response in ('y', 'yes')
```

## Example Usage

```python
interface = ConsoleInterface(manager)

# Display menu
interface.display_menu()

# Get input
user_input = interface.get_user_input()  # "add Buy milk"

# Display todos
todos = [Todo(1, "Task 1", ...), Todo(2, "Task 2", ...)]
interface.display_todos(todos)

# Display result
result = OperationResult(True, "Todo created", todo)
interface.display_result(result)

# Confirm action
if interface.confirm_action("Delete todo #1?"):
    # proceed with delete
```

## Test Cases

| ID | Scenario | Input/Action | Expected |
|----|----------|--------------|----------|
| CI-001 | Display menu | display_menu() | Menu printed |
| CI-002 | Get input | User types "hello" | Returns "hello" |
| CI-003 | Empty input | User presses Enter | Returns "" |
| CI-004 | Display empty list | display_todos([]) | "No todos found" |
| CI-005 | Display todos | display_todos([...]) | Formatted table |
| CI-006 | Success result | display_result(ok) | "✓ ..." printed |
| CI-007 | Error result | display_result(fail) | "✗ ..." to stderr |
| CI-008 | Confirm yes | User types "y" | Returns True |
| CI-009 | Confirm no | User types "n" | Returns False |
| CI-010 | Confirm default | User presses Enter | Returns False |
| CI-011 | Ctrl+C handling | KeyboardInterrupt | Returns "exit" |

## Extensibility

- Color support can be added via ANSI codes
- Rich library integration for advanced formatting
- Localization support for messages
- Different output modes (compact, verbose, JSON)
