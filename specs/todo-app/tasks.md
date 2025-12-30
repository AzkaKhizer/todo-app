# Tasks: Phase I Todo Application

**Input**: Design documents from `specs/todo-app/`
**Prerequisites**: plan.md, data-model.md, contracts/skills.md, contracts/subagents.md
**Specs**: 001-add-todo, 002-delete-todo, 003-update-todo, 004-view-todos, 005-toggle-todo

**Tests**: Manual verification (automated tests deferred to future phases per Constitution)

**Organization**: Tasks are organized by implementation phase per plan.md, with user stories mapped to their corresponding skills and subagents.

## Format: `[ID] [P?] [Story?] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story/feature this task belongs to (e.g., US-ADD, US-DEL)
- Include exact file paths in descriptions

## Path Conventions

Per plan.md structure:
```
src/
├── __init__.py
├── main.py
├── models/
├── skills/
├── subagents/
└── ui/
```

---

## Phase 1: Setup (Project Foundation)

**Purpose**: Create directory structure and Python package foundation

- [x] T001 Create src/ directory structure per plan.md (models/, skills/, subagents/, ui/)
- [x] T002 [P] Create src/__init__.py with package docstring
- [x] T003 [P] Create src/models/__init__.py for models package
- [x] T004 [P] Create src/skills/__init__.py for skills package
- [x] T005 [P] Create src/subagents/__init__.py for subagents package
- [x] T006 [P] Create src/ui/__init__.py for ui package

**Checkpoint**: All package directories exist and are importable

---

## Phase 2: Domain Models (Foundational - Blocking)

**Purpose**: Define all shared domain models and result types that ALL features depend on

**⚠️ CRITICAL**: No skill or subagent work can begin until this phase is complete

### Core Domain Entity

- [x] T007 Implement Todo dataclass in src/models/todo.py per data-model.md
  - frozen=True for immutability
  - Fields: id (int), title (str), description (str = ""), completed (bool = False)
  - Type annotations required

### Result Types

- [x] T008 Implement ValidationResult dataclass in src/models/results.py per data-model.md
  - Fields: is_valid (bool), errors (list[str]), validated_data (Any)
  - Factory methods: success(data), failure(*errors)
  - Invariant: is_valid implies errors is empty

- [x] T009 Implement OperationResult dataclass in src/models/results.py per data-model.md
  - Fields: success (bool), data (Any), error (str | None)
  - Factory methods: ok(data), fail(error)

- [x] T010 Implement ToggleResult dataclass in src/models/results.py per data-model.md
  - Fields: success (bool), todo (Todo | None), previous_status (bool | None), new_status (bool | None), error (str | None)
  - Factory methods: ok(todo, previous, new), fail(error)

- [x] T011 Update src/models/__init__.py to export Todo, ValidationResult, OperationResult, ToggleResult

**Checkpoint**: All models importable from src.models with `from src.models import Todo, ValidationResult, OperationResult, ToggleResult`

---

## Phase 3: Skills Layer (Parallel-Capable)

**Purpose**: Implement all atomic, stateless skills per contracts/skills.md

**Prerequisite**: Phase 2 (Domain Models) complete

### Skill Implementations (Can run in parallel - different files)

- [x] T012 [P] [US-ADD] Implement add_todo skill in src/skills/add_todo.py per contracts/skills.md
  - Signature: add_todo(id: int, title: str, description: str = "") -> Todo
  - Returns new immutable Todo with completed=False
  - Stateless, no I/O, no side effects

- [x] T013 [P] [US-DEL] Implement delete_todo skill in src/skills/delete_todo.py per contracts/skills.md
  - Signature: delete_todo(todos: list[Todo], id: int) -> tuple[list[Todo], Todo | None]
  - Returns (new_list, removed_todo) without mutating input
  - Stateless, no I/O, no side effects

- [x] T014 [P] [US-UPD] Implement update_todo skill in src/skills/update_todo.py per contracts/skills.md
  - Signature: update_todo(todo: Todo, title: str | None = None, description: str | None = None) -> Todo
  - Returns new Todo with updated fields, preserves unchanged fields
  - Stateless, no I/O, no side effects

- [x] T015 [P] [US-TOG] Implement toggle_completion skill in src/skills/toggle_todo.py per contracts/skills.md
  - Signature: toggle_completion(todo: Todo) -> Todo
  - Returns new Todo with completed = not todo.completed
  - Stateless, no I/O, no side effects

- [x] T016 [P] [US-VIEW] Implement format_todo skill in src/skills/format_todo.py per contracts/skills.md
  - Signature: format_todo(todo: Todo) -> str
  - Signature: format_todo_list(todos: list[Todo]) -> str
  - Format: "ID  | Status | Title | Description" with [ ] / [x] indicators
  - Returns "No todos found." for empty list
  - Stateless, no I/O, no side effects

- [x] T017 Update src/skills/__init__.py to export all skills

**Checkpoint**: All skills importable and callable with correct signatures

---

## Phase 4: StateManager Subagent

**Purpose**: Implement in-memory state management per contracts/subagents.md

**Prerequisite**: Phase 2 (Domain Models) complete

- [x] T018 Implement StateManager class in src/subagents/state_manager.py per contracts/subagents.md
  - Internal state: Dict[int, Todo] for storage, int for next_id
  - Methods:
    - get_all() -> list[Todo]: Return all todos sorted by ID
    - get_by_id(id: int) -> Todo | None: Return todo or None
    - add(todo: Todo) -> None: Store todo in state
    - update(todo: Todo) -> None: Replace todo with same ID
    - delete(id: int) -> Todo | None: Remove and return todo
    - exists(id: int) -> bool: Check if ID exists
    - generate_id() -> int: Return next ID and increment
    - count() -> int: Return number of todos

**Checkpoint**: StateManager can store, retrieve, and manage todos with ID generation

---

## Phase 5: ValidationAgent Subagent

**Purpose**: Implement centralized validation per contracts/subagents.md

**Prerequisite**: Phase 2 (Domain Models), Phase 4 (StateManager) complete

- [x] T019 Implement ValidationAgent class in src/subagents/validation_agent.py per contracts/subagents.md
  - Methods:
    - validate_title(title: str | None) -> ValidationResult
      - Error: "Title is required" (if None)
      - Error: "Title cannot be empty" (if empty)
      - Error: "Title cannot be only whitespace" (if whitespace-only)
    - validate_id(id: Any) -> ValidationResult
      - Error: "ID is required" (if None)
      - Error: "ID must be a number" (if not int)
      - Error: "ID must be a positive number" (if <= 0)
    - validate_id_exists(id: int, state_manager: StateManager) -> ValidationResult
      - Error: f"Todo with ID {id} not found" (if not exists)
    - validate_create_input(title: str | None, description: str | None) -> ValidationResult
    - validate_update_input(id: Any, title: str | None, description: str | None, state_manager: StateManager) -> ValidationResult

**Checkpoint**: ValidationAgent returns proper ValidationResult for all validation scenarios

---

## Phase 6: FormatAgent Subagent

**Purpose**: Implement display formatting per contracts/subagents.md

**Prerequisite**: Phase 3 (Skills - format_todo) complete

- [x] T020 Implement FormatAgent class in src/subagents/format_agent.py per contracts/subagents.md
  - Methods:
    - format_single(todo: Todo) -> str: Delegate to format_todo skill
    - format_list(todos: list[Todo]) -> str: Delegate to format_todo_list skill
    - format_empty_message() -> str: Return "No todos found."
    - format_success_message(operation: str, todo: Todo) -> str: Format confirmation
    - format_error_message(error: str) -> str: Format error display

**Checkpoint**: FormatAgent produces consistent, readable output for all display scenarios

---

## Phase 7: TodoManager Subagent (Orchestrator)

**Purpose**: Implement main orchestrator per contracts/subagents.md

**Prerequisite**: Phases 3-6 complete (all skills and supporting subagents)

- [x] T021 Implement TodoManager class in src/subagents/todo_manager.py per contracts/subagents.md
  - Constructor: __init__(state_manager, validation_agent, format_agent)
  - Inject dependencies for testability

- [x] T022 [US-ADD] Implement create_todo method in TodoManager
  - Signature: create_todo(title: str, description: str = "") -> OperationResult
  - Flow: validate → generate_id → add_todo skill → store → return result
  - Returns OperationResult.ok(todo) or OperationResult.fail(error)

- [x] T023 [US-DEL] Implement delete_todo method in TodoManager
  - Signature: delete_todo(id: int) -> OperationResult
  - Flow: validate_id → validate_exists → delete from state → return result
  - Returns OperationResult.ok(deleted_todo) or OperationResult.fail(error)

- [x] T024 [US-UPD] Implement update_todo method in TodoManager
  - Signature: update_todo(id: int, title: str | None = None, description: str | None = None) -> OperationResult
  - Flow: validate → get_by_id → update_todo skill → store → return result
  - Preserves unchanged fields

- [x] T025 [US-TOG] Implement toggle_todo method in TodoManager
  - Signature: toggle_todo(id: int) -> ToggleResult
  - Flow: validate_id → validate_exists → toggle_completion skill → store → return result
  - Returns ToggleResult with previous/new status

- [x] T026 [US-VIEW] Implement list_todos method in TodoManager
  - Signature: list_todos() -> OperationResult
  - Flow: get_all → format_list → return result
  - Handles empty list gracefully

- [x] T027 Update src/subagents/__init__.py to export StateManager, ValidationAgent, FormatAgent, TodoManager

**Checkpoint**: TodoManager can orchestrate all CRUD operations end-to-end

---

## Phase 8: User Interface

**Purpose**: Implement console interaction layer

**Prerequisite**: Phase 7 (TodoManager) complete

- [x] T028 Implement ConsoleUI class in src/ui/console.py
  - Methods:
    - display_menu(): Show numbered menu options
    - get_user_choice() -> str: Read and return user selection
    - get_title_input() -> str: Prompt for title
    - get_description_input() -> str: Prompt for optional description
    - get_id_input() -> str: Prompt for todo ID
    - display_result(message: str): Print result to console
    - display_error(error: str): Print error message
    - display_todos(formatted: str): Print todo list

- [x] T029 Implement input handling in ConsoleUI
  - Handle empty inputs gracefully
  - Parse ID input (convert to int, handle ValueError)
  - Strip whitespace from inputs
  - Support retry without restart

- [x] T030 Implement main menu loop in ConsoleUI
  - Options: 1-Add, 2-View, 3-Update, 4-Delete, 5-Toggle, 6-Exit
  - Route to appropriate TodoManager method
  - Display results/errors
  - Loop until exit

- [x] T031 Update src/ui/__init__.py to export ConsoleUI

**Checkpoint**: Console UI displays menu and handles all user interactions

---

## Phase 9: Application Entry Point

**Purpose**: Wire all components and create main entry point

**Prerequisite**: Phase 8 (User Interface) complete

- [x] T032 Implement main() function in src/main.py
  - Initialize StateManager
  - Initialize ValidationAgent
  - Initialize FormatAgent
  - Initialize TodoManager with dependencies
  - Initialize ConsoleUI with TodoManager
  - Start main menu loop

- [x] T033 Add if __name__ == "__main__": main() entry point

**Checkpoint**: Application runs with `python src/main.py` or `python -m src.main`

---

## Phase 10: Verification (Manual Testing)

**Purpose**: Verify all acceptance criteria from specs

**Prerequisite**: Phase 9 complete

### Add Todo Verification (spec: 001-add-todo)

- [x] T034 [US-ADD] Verify: Add todo with title only creates todo with unique ID, empty description, incomplete status
- [x] T035 [US-ADD] Verify: Add todo with title and description stores both correctly
- [x] T036 [US-ADD] Verify: Empty title is rejected with clear error message
- [x] T037 [US-ADD] Verify: Whitespace-only title is rejected with validation error
- [x] T038 [US-ADD] Verify: User can retry after validation error without restart

### Delete Todo Verification (spec: 002-delete-todo)

- [x] T039 [US-DEL] Verify: Delete existing todo removes it and shows confirmation with title
- [x] T040 [US-DEL] Verify: Delete non-existent ID shows "not found" error
- [x] T041 [US-DEL] Verify: Delete with invalid ID format shows validation error
- [x] T042 [US-DEL] Verify: Deleting one todo does not affect other todos

### Update Todo Verification (spec: 003-update-todo)

- [x] T043 [US-UPD] Verify: Update title only preserves description
- [x] T044 [US-UPD] Verify: Update description only preserves title
- [x] T045 [US-UPD] Verify: Update both title and description works
- [x] T046 [US-UPD] Verify: Update non-existent ID shows error
- [x] T047 [US-UPD] Verify: Update with whitespace-only title is rejected

### View Todos Verification (spec: 004-view-todos)

- [x] T048 [US-VIEW] Verify: View shows all todos with ID, title, description, status
- [x] T049 [US-VIEW] Verify: Empty list shows friendly "No todos found" message
- [x] T050 [US-VIEW] Verify: Completed [ ]/[x] status is visually distinguishable
- [x] T051 [US-VIEW] Verify: Todos display in ascending ID order

### Toggle Todo Verification (spec: 005-toggle-todo)

- [x] T052 [US-TOG] Verify: Toggle incomplete→complete shows new status
- [x] T053 [US-TOG] Verify: Toggle complete→incomplete shows new status
- [x] T054 [US-TOG] Verify: Toggle non-existent ID shows error
- [x] T055 [US-TOG] Verify: Toggle preserves title and description unchanged
- [x] T056 [US-TOG] Verify: Toggle twice returns to original status

### Constitution Compliance

- [x] T057 Verify: No manual coding - all code generated by Claude Code
- [x] T058 Verify: Skills are stateless with no side effects
- [x] T059 Verify: Subagents orchestrate without direct state mutation
- [x] T060 Verify: UI layer contains no business logic
- [x] T061 Verify: All errors handled gracefully, no crashes

**Checkpoint**: All acceptance criteria pass - Phase I complete

---

## Dependencies & Execution Order

### Phase Dependencies

```
Phase 1 (Setup)
     │
     ▼
Phase 2 (Domain Models) ◄─── BLOCKS ALL SUBSEQUENT PHASES
     │
     ├───────────────────────────────────────┐
     ▼                                       │
Phase 3 (Skills)                        Phase 4 (StateManager)
  [B1-B5 parallel]                           │
     │                                       ▼
     │                                  Phase 5 (ValidationAgent)
     │                                       │
     └───────────────┬───────────────────────┤
                     ▼                       │
              Phase 6 (FormatAgent)          │
                     │                       │
                     └───────────────────────┤
                                             ▼
                                    Phase 7 (TodoManager)
                                             │
                                             ▼
                                    Phase 8 (User Interface)
                                             │
                                             ▼
                                    Phase 9 (Entry Point)
                                             │
                                             ▼
                                    Phase 10 (Verification)
```

### Parallel Opportunities

**Phase 1**: T002-T006 can run in parallel (different __init__.py files)
**Phase 3**: T012-T016 can run in parallel (different skill files)
**Phase 10**: Verification tasks can be grouped by feature

### Within Each Phase

- Tasks are numbered sequentially within phase
- Dependencies noted in task descriptions
- Complete phase checkpoint before proceeding

---

## Implementation Strategy

### MVP First (Add + View)

1. Complete Phases 1-2 (Setup + Models)
2. Complete T012 (AddTodo skill) + T016 (FormatTodo skill)
3. Complete Phases 4-7 for create_todo + list_todos only
4. Complete Phase 8-9 with Add and View menu options
5. **STOP and VALIDATE**: Can add and view todos

### Incremental Delivery

1. MVP: Add + View → Functional todo list creation
2. Add Delete → Remove unwanted todos
3. Add Update → Correct mistakes
4. Add Toggle → Track completion
5. Each increment adds value independently

### Task Counts by Feature

| Feature | Tasks |
|---------|-------|
| Setup | 6 |
| Domain Models | 5 |
| Skills | 6 |
| StateManager | 1 |
| ValidationAgent | 1 |
| FormatAgent | 1 |
| TodoManager | 7 |
| User Interface | 4 |
| Entry Point | 2 |
| Verification | 28 |
| **Total** | **61** |

---

## Notes

- [P] tasks = different files, no dependencies
- [US-XXX] label maps task to specific user story/feature
- No automated tests in Phase I per Constitution
- Manual verification tasks substitute for automated tests
- Commit after each phase completion
- Stop at any checkpoint to validate progress
