# Subagent: ApplicationController

**Type**: Orchestrator
**Version**: 1.0.0
**Created**: 2025-12-29

---

## Overview

The ApplicationController is the main orchestrator subagent that manages the application lifecycle, routes commands to appropriate handlers, and coordinates all other subagents.

## Purpose

- Bootstrap and initialize all application components
- Manage the main application loop (REPL)
- Route parsed commands to TodoManager
- Handle application shutdown gracefully
- Coordinate subagent interactions

## Interface

```python
class ApplicationController:
    def __init__(
        self,
        interface: ConsoleInterface,
        parser: CommandParser,
        manager: TodoManager
    ):
        self._interface = interface
        self._parser = parser
        self._manager = manager
        self._running = False

    def run(self) -> int:
        """
        Main application entry point.
        Returns exit code (0 = success, 1 = error).
        """
        ...

    def initialize(self) -> None:
        """Bootstrap all components."""
        ...

    def shutdown(self) -> None:
        """Graceful cleanup."""
        ...

    def route_command(self, command: Command) -> OperationResult:
        """Dispatch command to appropriate handler."""
        ...
```

## Skills Used

None directly - orchestrates subagents.

## Input/Output

### Input
- None (entry point)

### Output
- Exit code: `0` for success, `1` for error

## Dependencies

| Dependency | Type | Purpose |
|------------|------|---------|
| `ConsoleInterface` | Injected | User I/O |
| `CommandParser` | Injected | Parse input |
| `TodoManager` | Injected | Execute commands |

## Lifecycle

```
┌─────────────────────────────────────────────────────────────┐
│                    ApplicationController                     │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  1. initialize()                                             │
│     ├── Create TodoRepository                                │
│     ├── Create TodoManager(repository)                       │
│     ├── Create ConsoleInterface(manager)                     │
│     └── Create CommandParser()                               │
│                                                              │
│  2. run()                                                    │
│     ├── Display welcome message                              │
│     └── Enter main loop:                                     │
│         ┌─────────────────────────────────────────────────┐  │
│         │  a. interface.display_menu()                    │  │
│         │  b. input = interface.get_user_input()          │  │
│         │  c. command = parser.parse(input)               │  │
│         │  d. if ParseError: display error, continue      │  │
│         │  e. if ExitCommand: break                       │  │
│         │  f. result = route_command(command)             │  │
│         │  g. interface.display_result(result)            │  │
│         │  h. repeat                                      │  │
│         └─────────────────────────────────────────────────┘  │
│                                                              │
│  3. shutdown()                                               │
│     ├── Display goodbye message                              │
│     └── Cleanup resources                                    │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

## Command Routing

```python
def route_command(self, command: Command) -> OperationResult:
    match command:
        case CreateCommand():
            return self._manager.create(command)
        case DeleteCommand():
            return self._manager.delete(command)
        case UpdateCommand():
            return self._manager.update(command)
        case ListCommand():
            return self._manager.list(command)
        case ToggleCommand():
            return self._manager.toggle(command)
        case ViewCommand():
            return self._manager.get(command)
        case HelpCommand():
            self._interface.display_help()
            return OperationResult.ok(message="Help displayed")
        case _:
            return OperationResult.fail(
                "UNKNOWN_COMMAND",
                f"Unknown command type: {type(command)}"
            )
```

## Main Loop

```python
def run(self) -> int:
    try:
        self.initialize()
        self._running = True

        self._interface.display_message("Welcome to Todo App!")

        while self._running:
            self._interface.display_menu()
            user_input = self._interface.get_user_input()

            if not user_input:
                continue

            result = self._parser.parse(user_input)

            if isinstance(result, ParseError):
                self._interface.display_error(result.message)
                continue

            if isinstance(result, ExitCommand):
                break

            operation_result = self.route_command(result)
            self._interface.display_result(operation_result)

        self.shutdown()
        return 0

    except Exception as e:
        self._interface.display_error(f"Fatal error: {e}")
        return 1
```

## Factory Method

```python
@classmethod
def create(cls) -> "ApplicationController":
    """Factory method to create fully wired application."""
    repository = InMemoryTodoRepository()
    manager = TodoManager(repository)
    parser = CommandParser()
    interface = ConsoleInterface(manager)

    return cls(interface, parser, manager)
```

## Entry Point

```python
# main.py
def main() -> int:
    app = ApplicationController.create()
    return app.run()

if __name__ == "__main__":
    import sys
    sys.exit(main())
```

## Example Session

```
$ python main.py

Welcome to Todo App!

╔════════════════════════════════════╗
║       TODO APPLICATION             ║
╚════════════════════════════════════╝
> add Buy groceries Milk and bread
✓ Todo #1 created: 'Buy groceries'

> add Complete Phase I
✓ Todo #2 created: 'Complete Phase I'

> list
ID  | Status | Title
----|--------|------------------
1   | [ ]    | Buy groceries
2   | [ ]    | Complete Phase I

Total: 2 todos (0 completed, 2 pending)

> toggle 2
✓ Todo #2 marked as complete

> list completed
ID  | Status | Title
----|--------|------------------
2   | [x]    | Complete Phase I

Total: 1 completed todo

> delete 1
✓ Todo deleted successfully

> exit
Goodbye!
```

## Test Cases

| ID | Scenario | Action | Expected |
|----|----------|--------|----------|
| AC-001 | Initialize | create() | All components wired |
| AC-002 | Run empty | Start, exit | Exit code 0 |
| AC-003 | Add command | "add Task" | Todo created |
| AC-004 | List command | "list" | Todos displayed |
| AC-005 | Delete command | "delete 1" | Todo deleted |
| AC-006 | Invalid command | "foo" | Error displayed |
| AC-007 | Parse error | "delete" | Error displayed |
| AC-008 | Help command | "help" | Help displayed |
| AC-009 | Exit command | "exit" | Loop ends |
| AC-010 | Ctrl+C | KeyboardInterrupt | Graceful exit |
| AC-011 | Fatal error | Exception | Exit code 1 |
| AC-012 | Multiple ops | Add, toggle, list | All succeed |

## Error Handling

1. **Parse Errors**: Display message, continue loop
2. **Operation Errors**: Display result, continue loop
3. **Fatal Errors**: Log, display message, exit with code 1
4. **Keyboard Interrupt**: Graceful shutdown

## Extensibility

- Plugin system for new command types
- Middleware for logging/metrics
- Configuration file support
- Multiple interface adapters (CLI, GUI, API)
