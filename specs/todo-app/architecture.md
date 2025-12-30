# Phase I: Skills and Subagents Architecture

**Feature**: In-Memory Python Todo Console Application
**Created**: 2025-12-29
**Status**: Architecture Design
**Phase**: I - Foundation

---

## Overview

This document defines the **Skill and Subagent architecture** for an in-memory Python Todo console application. All components are designed to be:
- **Reusable** across future phases
- **Modular** following clean architecture principles
- **Testable** in isolation
- **Extensible** without breaking existing functionality

### Architecture Principles

1. **Single Responsibility**: Each Skill performs exactly one operation
2. **Dependency Inversion**: Subagents depend on abstractions, not implementations
3. **Interface Segregation**: Skills expose minimal, focused interfaces
4. **Open/Closed**: New features through extension, not modification

---

## Project Structure

```
specs/todo-app/
├── architecture.md          # This file - overview
├── architecture.json        # Structured JSON version
├── data-model.md            # Data model specification
│
├── skills/                  # Individual skill specifications
│   ├── README.md            # Skills overview
│   ├── add_todo.md          # AddTodo skill spec
│   ├── delete_todo.md       # DeleteTodo skill spec
│   ├── update_todo.md       # UpdateTodo skill spec
│   ├── view_todos.md        # ViewTodos skill spec
│   ├── toggle_completion.md # ToggleCompletion skill spec
│   ├── get_todo_by_id.md    # GetTodoById skill spec
│   └── validate_input.md    # ValidateInput skill spec
│
└── subagents/               # Individual subagent specifications
    ├── README.md            # Subagents overview
    ├── application_controller.md
    ├── todo_manager.md
    ├── console_interface.md
    └── command_parser.md
```

> **Note**: Each skill and subagent has its own detailed specification file.
> This document provides an overview; refer to individual files for complete details.

---

## Data Model

### Core Entity: Todo

```
Todo {
    id: int (auto-generated, unique)
    title: str (required, 1-100 chars)
    description: str (optional, 0-500 chars)
    completed: bool (default: False)
    created_at: datetime (auto-generated)
    updated_at: datetime (auto-updated on change)
}
```

### Value Objects

```
TodoId: int (positive integer, immutable)
TodoTitle: str (non-empty, max 100 chars)
TodoDescription: str (max 500 chars, may be empty)
CompletionStatus: bool
```

### Result Types

```
OperationResult {
    success: bool
    message: str
    data: Optional[Any]
    error_code: Optional[str]
}
```

---

## Skills Catalog

Skills are atomic, reusable capabilities that perform single operations.

> **Detailed specifications**: See [skills/](./skills/) folder for complete skill documentation.

### 1. AddTodo

| Attribute | Value |
|-----------|-------|
| **Name** | `AddTodo` |
| **Description** | Creates a new todo item and adds it to the in-memory store |
| **Inputs** | `title: str` (required), `description: str` (optional, default: "") |
| **Output** | `OperationResult` containing created `Todo` object |
| **Validation** | Title: non-empty, max 100 chars; Description: max 500 chars |
| **Side Effects** | Adds entry to TodoRepository |
| **Idempotent** | No (creates new entry each call) |
| **Errors** | `VALIDATION_ERROR` (invalid input), `STORAGE_ERROR` (repository failure) |

**Contract**:
```
Input:  { title: "Buy groceries", description: "Milk, eggs, bread" }
Output: { success: true, data: Todo(id=1, title="Buy groceries", ...), message: "Todo created" }
```

---

### 2. DeleteTodo

| Attribute | Value |
|-----------|-------|
| **Name** | `DeleteTodo` |
| **Description** | Removes a todo item from the in-memory store by ID |
| **Inputs** | `id: int` (required, positive integer) |
| **Output** | `OperationResult` with success/failure status |
| **Validation** | ID must be positive integer and exist in store |
| **Side Effects** | Removes entry from TodoRepository |
| **Idempotent** | Yes (deleting non-existent ID returns same result) |
| **Errors** | `NOT_FOUND` (ID doesn't exist), `VALIDATION_ERROR` (invalid ID format) |

**Contract**:
```
Input:  { id: 1 }
Output: { success: true, data: null, message: "Todo deleted successfully" }
```

---

### 3. UpdateTodo

| Attribute | Value |
|-----------|-------|
| **Name** | `UpdateTodo` |
| **Description** | Updates title and/or description of an existing todo |
| **Inputs** | `id: int` (required), `title: str` (optional), `description: str` (optional) |
| **Output** | `OperationResult` containing updated `Todo` object |
| **Validation** | At least one of title/description must be provided; same validation rules as AddTodo |
| **Side Effects** | Updates entry in TodoRepository, updates `updated_at` timestamp |
| **Idempotent** | Yes (same input produces same state) |
| **Errors** | `NOT_FOUND`, `VALIDATION_ERROR`, `NO_CHANGES` (no fields to update) |

**Contract**:
```
Input:  { id: 1, title: "Updated title" }
Output: { success: true, data: Todo(id=1, title="Updated title", ...), message: "Todo updated" }
```

---

### 4. ViewTodos

| Attribute | Value |
|-----------|-------|
| **Name** | `ViewTodos` |
| **Description** | Retrieves all todos from the in-memory store |
| **Inputs** | `filter: str` (optional: "all", "completed", "pending"; default: "all") |
| **Output** | `OperationResult` containing `List[Todo]` |
| **Validation** | Filter must be valid enum value |
| **Side Effects** | None (read-only) |
| **Idempotent** | Yes |
| **Errors** | `VALIDATION_ERROR` (invalid filter value) |

**Contract**:
```
Input:  { filter: "pending" }
Output: { success: true, data: [Todo(...), Todo(...)], message: "Found 2 todos" }
```

---

### 5. ToggleCompletion

| Attribute | Value |
|-----------|-------|
| **Name** | `ToggleCompletion` |
| **Description** | Toggles the completed status of a todo (complete <-> incomplete) |
| **Inputs** | `id: int` (required) |
| **Output** | `OperationResult` containing updated `Todo` object |
| **Validation** | ID must exist |
| **Side Effects** | Updates `completed` field and `updated_at` timestamp |
| **Idempotent** | No (toggles state each call) |
| **Errors** | `NOT_FOUND`, `VALIDATION_ERROR` |

**Contract**:
```
Input:  { id: 1 }
Output: { success: true, data: Todo(id=1, completed=true, ...), message: "Todo marked as complete" }
```

---

### 6. GetTodoById (Supporting Skill)

| Attribute | Value |
|-----------|-------|
| **Name** | `GetTodoById` |
| **Description** | Retrieves a single todo by its ID |
| **Inputs** | `id: int` (required) |
| **Output** | `OperationResult` containing `Todo` object or null |
| **Validation** | ID must be positive integer |
| **Side Effects** | None (read-only) |
| **Idempotent** | Yes |
| **Errors** | `NOT_FOUND`, `VALIDATION_ERROR` |

**Contract**:
```
Input:  { id: 1 }
Output: { success: true, data: Todo(id=1, ...), message: "Todo found" }
```

---

### 7. ValidateInput (Supporting Skill)

| Attribute | Value |
|-----------|-------|
| **Name** | `ValidateInput` |
| **Description** | Validates input data against schema rules |
| **Inputs** | `data: dict`, `schema: str` ("todo_create", "todo_update", "todo_id") |
| **Output** | `OperationResult` with validation status and error details |
| **Validation** | Schema must be known |
| **Side Effects** | None |
| **Idempotent** | Yes |
| **Errors** | `UNKNOWN_SCHEMA` |

**Contract**:
```
Input:  { data: {title: ""}, schema: "todo_create" }
Output: { success: false, error_code: "VALIDATION_ERROR", message: "Title cannot be empty" }
```

---

## Subagents

Subagents are autonomous modules that orchestrate Skills to accomplish higher-level tasks.

> **Detailed specifications**: See [subagents/](./subagents/) folder for complete subagent documentation.

### 1. TodoManager

| Attribute | Value |
|-----------|-------|
| **Name** | `TodoManager` |
| **Purpose** | Core subagent managing all Todo CRUD operations |
| **Responsibility** | Orchestrates business logic, validates operations, manages state consistency |

**Skills Used**:
- `AddTodo` - Create new todos
- `DeleteTodo` - Remove todos
- `UpdateTodo` - Modify todos
- `ViewTodos` - List todos
- `ToggleCompletion` - Toggle status
- `GetTodoById` - Retrieve single todo
- `ValidateInput` - Pre-validate inputs

**Interface**:
```
Input:  Command objects (CreateCommand, DeleteCommand, UpdateCommand, etc.)
Output: OperationResult with appropriate data
```

**State Management**:
- Maintains reference to TodoRepository
- Ensures atomic operations
- Handles error recovery

**Dependencies**:
- `TodoRepository` (injected)

**Error Handling**:
- Catches skill-level errors
- Translates to user-friendly messages
- Logs operations for debugging

---

### 2. ConsoleInterface

| Attribute | Value |
|-----------|-------|
| **Name** | `ConsoleInterface` |
| **Purpose** | Handles all console I/O, menu display, and user interaction |
| **Responsibility** | Parse user input, display output, manage application flow |

**Skills Used** (Indirect via TodoManager):
- All Todo skills through TodoManager delegation

**Interface**:
```
Input:  Raw user input from stdin
Output: Formatted text to stdout/stderr
```

**Operations**:
- `display_menu()` - Show main menu options
- `get_user_input(prompt: str)` - Read and return user input
- `display_todos(todos: List[Todo])` - Format and display todo list
- `display_result(result: OperationResult)` - Show operation feedback
- `display_error(message: str)` - Show error messages
- `confirm_action(message: str)` - Get yes/no confirmation

**Dependencies**:
- `TodoManager` (injected)

**Error Handling**:
- Catches invalid input
- Provides retry prompts
- Graceful exit handling

---

### 3. CommandParser

| Attribute | Value |
|-----------|-------|
| **Name** | `CommandParser` |
| **Purpose** | Parses raw user input into structured command objects |
| **Responsibility** | Tokenize input, map to commands, extract parameters |

**Skills Used**:
- `ValidateInput` - Validate parsed parameters

**Interface**:
```
Input:  Raw string input (e.g., "add Buy milk", "delete 5")
Output: Command object or ParseError
```

**Supported Commands**:
| Command | Pattern | Parsed To |
|---------|---------|-----------|
| Add | `add <title> [description]` | `CreateCommand(title, description)` |
| Delete | `delete <id>` or `del <id>` | `DeleteCommand(id)` |
| Update | `update <id> <title> [description]` | `UpdateCommand(id, title, description)` |
| List | `list [filter]` or `ls [filter]` | `ListCommand(filter)` |
| Toggle | `toggle <id>` or `done <id>` | `ToggleCommand(id)` |
| View | `view <id>` | `ViewCommand(id)` |
| Help | `help` or `?` | `HelpCommand()` |
| Exit | `exit` or `quit` or `q` | `ExitCommand()` |

**Dependencies**:
- None (standalone)

**Error Handling**:
- Returns `ParseError` for unrecognized commands
- Provides helpful suggestions for typos

---

### 4. ApplicationController

| Attribute | Value |
|-----------|-------|
| **Name** | `ApplicationController` |
| **Purpose** | Main application orchestrator, manages lifecycle and routing |
| **Responsibility** | Bootstrap application, route commands, manage main loop |

**Skills Used**:
- None directly (orchestrates Subagents)

**Interface**:
```
Input:  None (entry point)
Output: Exit code (0 = success, 1 = error)
```

**Operations**:
- `run()` - Main application loop
- `initialize()` - Bootstrap all components
- `shutdown()` - Graceful cleanup
- `route_command(command)` - Dispatch to appropriate handler

**Dependencies**:
- `ConsoleInterface` (injected)
- `CommandParser` (injected)
- `TodoManager` (injected)

**Lifecycle**:
```
1. initialize() - Create and wire all components
2. run() - Enter main loop
   a. Display menu (ConsoleInterface)
   b. Get input (ConsoleInterface)
   c. Parse command (CommandParser)
   d. Execute command (TodoManager)
   e. Display result (ConsoleInterface)
   f. Repeat until ExitCommand
3. shutdown() - Cleanup and exit
```

---

## Infrastructure Components

### TodoRepository

| Attribute | Value |
|-----------|-------|
| **Name** | `TodoRepository` |
| **Purpose** | In-memory storage abstraction for Todo entities |
| **Type** | Infrastructure Component (not a Subagent) |

**Interface**:
```python
class TodoRepository(Protocol):
    def add(self, todo: Todo) -> Todo
    def get(self, id: int) -> Optional[Todo]
    def get_all(self) -> List[Todo]
    def update(self, todo: Todo) -> Todo
    def delete(self, id: int) -> bool
    def exists(self, id: int) -> bool
    def count(self) -> int
    def clear(self) -> None
    def next_id(self) -> int
```

**Implementation**: `InMemoryTodoRepository`
- Uses Python `dict` for O(1) lookups
- Auto-incrementing ID counter
- Thread-safe for future extension

---

## Dependency Graph

```
┌─────────────────────────────────────────────────────────────┐
│                   ApplicationController                      │
│                    (Orchestrator)                            │
└──────────────┬──────────────┬───────────────────────────────┘
               │              │                    │
               ▼              ▼                    ▼
┌──────────────────┐ ┌────────────────┐ ┌─────────────────────┐
│ ConsoleInterface │ │ CommandParser  │ │    TodoManager      │
│   (I/O Layer)    │ │ (Input Parse)  │ │  (Business Logic)   │
└──────────────────┘ └───────┬────────┘ └──────────┬──────────┘
                             │                     │
                             ▼                     ▼
                    ┌────────────────┐    ┌────────────────┐
                    │ ValidateInput  │    │    Skills      │
                    │   (Skill)      │    │ (Add/Del/Upd..)│
                    └────────────────┘    └───────┬────────┘
                                                  │
                                                  ▼
                                         ┌────────────────┐
                                         │ TodoRepository │
                                         │  (In-Memory)   │
                                         └────────────────┘
```

---

## Command Flow Example

### User adds a new todo:

```
1. User types: "add Buy groceries Get milk and bread"

2. ConsoleInterface.get_user_input()
   → Returns: "add Buy groceries Get milk and bread"

3. CommandParser.parse("add Buy groceries Get milk and bread")
   → Returns: CreateCommand(title="Buy groceries", description="Get milk and bread")

4. ApplicationController.route_command(CreateCommand)
   → Delegates to TodoManager

5. TodoManager.create(CreateCommand)
   a. ValidateInput.validate(data, "todo_create") → success
   b. AddTodo.execute(title, description)
      - TodoRepository.next_id() → 1
      - TodoRepository.add(Todo(id=1, title="Buy groceries", ...))
   → Returns: OperationResult(success=true, data=Todo(...))

6. ConsoleInterface.display_result(result)
   → Prints: "✓ Todo #1 created: 'Buy groceries'"
```

---

## Extensibility Points

### Phase II Preparation (File Storage)
- `TodoRepository` interface allows swapping `InMemoryTodoRepository` → `FileRepository`
- No changes needed to Skills or Subagents

### Phase III Preparation (Database)
- Same `TodoRepository` interface → `DatabaseRepository`
- Add `DatabaseConnection` infrastructure component

### Future Skill Extensions
| Potential Skill | Purpose |
|-----------------|---------|
| `SearchTodos` | Full-text search across title/description |
| `FilterTodos` | Advanced filtering (date, status, tags) |
| `SortTodos` | Custom sorting options |
| `BulkDelete` | Delete multiple todos at once |
| `ExportTodos` | Export to JSON/CSV format |
| `ImportTodos` | Import from external source |

### Future Subagent Extensions
| Potential Subagent | Purpose |
|--------------------|---------|
| `NotificationManager` | Handle reminders and alerts |
| `SyncManager` | Synchronize with external services |
| `BackupManager` | Handle data backup/restore |

---

## Acceptance Criteria

### Skills
- [ ] Each skill is independently testable
- [ ] Each skill has single responsibility
- [ ] Skills return consistent `OperationResult` types
- [ ] Skills validate inputs before processing
- [ ] Skills are stateless (state lives in Repository)

### Subagents
- [ ] Subagents have clearly defined boundaries
- [ ] Dependencies are injected, not created
- [ ] Subagents handle errors gracefully
- [ ] Communication is through defined interfaces

### Architecture
- [ ] No circular dependencies
- [ ] Repository is abstracted behind interface
- [ ] Business logic isolated from I/O concerns
- [ ] Easy to add new Skills without modifying existing code

---

## Non-Goals (Phase I)

- Persistent storage (file/database)
- Multi-user support
- Authentication/authorization
- Network/API access
- Rich text formatting in descriptions
- Due dates or priorities
- Tags or categories
- Undo/redo functionality

---

## References

- Clean Architecture (Robert C. Martin)
- Hexagonal Architecture (Alistair Cockburn)
- Python typing and Protocol classes (PEP 544)
