# Feature Specification: Toggle Todo Completion

**Feature Branch**: `005-toggle-todo`
**Created**: 2025-12-29
**Status**: Draft
**Input**: User description: "Mark a todo as complete or incomplete to track task progress"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Mark Todo as Complete (Priority: P1)

As a user, I want to mark an incomplete todo as complete so that I can track
which tasks I have finished.

**Why this priority**: Marking tasks complete is the core tracking functionality.
Without this, users cannot indicate progress on their tasks.

**Independent Test**: Can be fully tested by creating an incomplete todo,
toggling it, and verifying the status changes to complete.

**Acceptance Scenarios**:

1. **Given** an incomplete todo with ID 1 exists, **When** the user toggles
   todo 1, **Then** the todo is marked as complete and the user receives
   confirmation showing the new status.

2. **Given** multiple incomplete todos exist, **When** the user toggles one
   specific todo, **Then** only that todo's status changes and all other todos
   remain unchanged.

---

### User Story 2 - Mark Todo as Incomplete (Priority: P1)

As a user, I want to mark a completed todo as incomplete so that I can reopen
tasks that need more work or were marked complete by mistake.

**Why this priority**: Users need to be able to correct mistakes or reopen tasks.
This is equally important as marking complete.

**Independent Test**: Can be fully tested by creating a complete todo, toggling
it, and verifying the status changes to incomplete.

**Acceptance Scenarios**:

1. **Given** a complete todo with ID 1 exists, **When** the user toggles todo 1,
   **Then** the todo is marked as incomplete and the user receives confirmation.

2. **Given** a todo has been toggled complete and then toggled again, **When**
   the user views the todo, **Then** it shows as incomplete.

---

### User Story 3 - Toggle Non-Existent Todo (Priority: P2)

As a user, I want to receive clear feedback when I try to toggle a todo that
does not exist so that I know why my action failed.

**Why this priority**: Error handling for invalid operations improves user
experience but requires core toggle functionality first.

**Independent Test**: Can be fully tested by attempting to toggle a non-existent
ID and verifying an appropriate error message is displayed.

**Acceptance Scenarios**:

1. **Given** no todo with ID 99 exists, **When** the user attempts to toggle
   todo 99, **Then** the system displays an error message indicating the todo
   was not found.

---

### User Story 4 - Invalid Toggle Input (Priority: P3)

As a user, I want to receive clear feedback when my toggle input is invalid so
that I can correct it and retry.

**Why this priority**: Input validation improves robustness but the core toggle
flow must work first.

**Independent Test**: Can be fully tested by entering invalid inputs (non-integer
ID, negative ID, empty) and verifying validation errors appear.

**Acceptance Scenarios**:

1. **Given** the application is running, **When** the user enters a non-integer
   value like "abc" as the ID, **Then** the system displays a validation error.

2. **Given** the application is running, **When** the user enters a negative
   number like -5 as the ID, **Then** the system displays an error explaining
   IDs must be positive.

---

### Edge Cases

- What happens when toggling a todo multiple times in succession?
  **Assumption**: Each toggle inverts the status; toggling twice returns to
  original state.
- What happens when toggling the only todo in the list?
  **Assumption**: Normal behavior; the todo's status is inverted.
- Does toggling affect other todo fields (title, description)?
  **Assumption**: No; only completion status changes.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST allow users to toggle the completion status of a todo
  by specifying its ID.
- **FR-002**: System MUST change an incomplete todo to complete when toggled.
- **FR-003**: System MUST change a complete todo to incomplete when toggled.
- **FR-004**: System MUST validate that the provided ID is a positive integer.
- **FR-005**: System MUST validate that a todo with the specified ID exists.
- **FR-006**: System MUST display a confirmation message after successful toggle
  showing the todo's new status.
- **FR-007**: System MUST display a clear error message when the ID is invalid.
- **FR-008**: System MUST display a clear error message when no todo with the
  specified ID exists.
- **FR-009**: System MUST allow the user to retry after any error without
  restarting the application.
- **FR-010**: System MUST NOT modify any other todo fields (title, description)
  when toggling.
- **FR-011**: System MUST NOT affect other todos when toggling a specific todo.

### Key Entities

- **Todo**: The task item to be toggled. Contains:
  - Unique identifier (integer)
  - Title (string)
  - Description (optional string)
  - Completion status (boolean) - the field being toggled

- **ValidationResult**: Outcome of ID validation. Contains:
  - Success indicator (boolean)
  - Error messages (list of strings)
  - Validated ID (integer, if valid)

- **ToggleResult**: Outcome of toggle operation. Contains:
  - Success indicator (boolean)
  - Updated todo (if successful)
  - Previous status (boolean)
  - New status (boolean)
  - Error message (if failed)

## Architectural Constraints

This feature MUST follow the layered architecture defined in the Constitution:

```
UserInterface
     ↓
TodoManager (orchestrator subagent)
     ↓
├── ValidationAgent
├── StateManager
     ↓
ToggleCompletion Skill
```

### Layer Responsibilities

- **UserInterface**: Prompts user for todo ID, displays confirmation or error
  messages showing old and new status. MUST NOT change state directly.
- **TodoManager**: Orchestrates the toggle flow - requests ID validation,
  retrieves todo via StateManager, delegates toggle to ToggleCompletion skill,
  stores updated todo via StateManager.
- **ValidationAgent**: Validates ID format and existence. Returns structured
  ValidationResult. Reuses validation logic from other features.
- **StateManager**: Provides todo lookup by ID, persists updated todo in memory,
  replaces the old todo with toggled version.
- **ToggleCompletion Skill**: Inverts the completion status of a Todo. Stateless
  and pure - receives Todo, returns new Todo with status flipped.

### Skill Definition - ToggleCompletion

**Responsibility**: Create a new Todo with completion status inverted.

**Inputs**: todo (Todo)

**Outputs**: updated_todo (Todo) - new Todo with completion status flipped

**Preconditions**: Todo exists and ID has been validated.

**Postconditions**: Returned Todo has completion status opposite of input Todo;
all other fields (id, title, description) remain unchanged.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can toggle a todo's status in under 5 seconds from prompt
  to confirmation.
- **SC-002**: 100% of valid toggle requests result in the completion status
  being inverted.
- **SC-003**: 100% of toggle operations preserve all non-status fields (title,
  description, ID) unchanged.
- **SC-004**: 100% of invalid ID formats are rejected with clear error messages.
- **SC-005**: 100% of requests to toggle non-existent IDs display appropriate
  "not found" error messages.
- **SC-006**: Users can retry after any error without restarting the application.
- **SC-007**: Toggling a todo twice returns it to its original status 100% of
  the time.

## Assumptions

- IDs are positive integers (consistent with other Todo specs).
- Toggle is idempotent in pairs: toggle(toggle(todo)) == todo.
- No confirmation prompt before toggle ("Are you sure?") in Phase I.
- Toggle operation only affects completion status; title and description
  cannot be changed via toggle.
- ValidationAgent from Add/Delete/Update is reused for ID validation.

## Non-Goals

- Bulk toggling (toggling multiple todos at once)
- Completion timestamps (recording when a todo was completed)
- Completion history/audit trail
- Direct set to complete/incomplete (only toggle, not explicit set)
- Data persistence (excluded from Phase I per Constitution)

## Future Compatibility Notes

- ToggleCompletion skill returns a new Todo rather than mutating, supporting
  future immutable state patterns and event sourcing.
- ToggleResult includes both previous and new status, enabling future audit
  logging and analytics.
- Completion status field is designed to be extensible for future workflow
  states (e.g., "in progress", "blocked", "archived").
- ValidationAgent is shared across all CRUD operations for consistency.
