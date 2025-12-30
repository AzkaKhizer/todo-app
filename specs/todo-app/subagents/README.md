# Subagents

Subagents are autonomous modules that orchestrate Skills and manage specific responsibilities within the application.

## Subagent Catalog

| Subagent | File | Type | Purpose |
|----------|------|------|---------|
| ApplicationController | [application_controller.md](./application_controller.md) | Orchestrator | Lifecycle & routing |
| TodoManager | [todo_manager.md](./todo_manager.md) | Business Logic | CRUD operations |
| ConsoleInterface | [console_interface.md](./console_interface.md) | I/O Layer | User interaction |
| CommandParser | [command_parser.md](./command_parser.md) | Input Processing | Parse commands |

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                   ApplicationController                      │
│                    (Orchestrator)                            │
│  - Lifecycle management                                      │
│  - Command routing                                           │
│  - Error handling                                            │
└──────────────┬──────────────┬───────────────────────────────┘
               │              │                    │
               ▼              ▼                    ▼
┌──────────────────┐ ┌────────────────┐ ┌─────────────────────┐
│ ConsoleInterface │ │ CommandParser  │ │    TodoManager      │
│   (I/O Layer)    │ │ (Input Parse)  │ │  (Business Logic)   │
│                  │ │                │ │                     │
│ - Display menu   │ │ - Tokenize     │ │ - CRUD operations   │
│ - Get input      │ │ - Map commands │ │ - State management  │
│ - Show results   │ │ - Extract args │ │ - Error recovery    │
└──────────────────┘ └────────────────┘ └─────────────────────┘
```

## Subagent Properties

All subagents share these properties:

1. **Single Responsibility**: Each subagent has one primary purpose
2. **Dependency Injection**: Dependencies are injected, not created
3. **Testable**: Can be unit tested in isolation
4. **Interface-Driven**: Communicate through defined contracts

## Data Flow

```
User Input
    │
    ▼
ConsoleInterface.get_user_input()
    │
    ▼
CommandParser.parse()
    │
    ├── ParseError ──→ ConsoleInterface.display_error()
    │
    ▼
ApplicationController.route_command()
    │
    ▼
TodoManager.<operation>()
    │
    ▼
OperationResult
    │
    ▼
ConsoleInterface.display_result()
    │
    ▼
User Output
```

## Dependency Graph

```
ApplicationController
    │
    ├──→ ConsoleInterface
    │        │
    │        └──→ TodoManager
    │
    ├──→ CommandParser
    │        │
    │        └──→ ValidateInput (skill)
    │
    └──→ TodoManager
             │
             ├──→ Skills (AddTodo, DeleteTodo, etc.)
             │
             └──→ TodoRepository
```

## Creating New Subagents

When adding a new subagent:

1. Create specification file in this directory
2. Define purpose, interface, and dependencies
3. List skills used (if any)
4. Document input/output contracts
5. Include test cases
6. Update this README
