# Feature Specification: Delete Todo

**Feature Branch**: `002-delete-todo`
**Created**: 2025-12-29
**Status**: Draft
**Input**: User description: "Delete a todo by its ID to remove tasks no longer needed"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Delete Existing Todo (Priority: P1)

As a user, I want to delete a todo by entering its ID so that I can remove tasks
that are no longer relevant or needed.

**Why this priority**: This is the core functionality - users must be able to
remove todos to maintain a clean, relevant task list. Without deletion, the
list becomes cluttered with obsolete items.

**Independent Test**: Can be fully tested by creating a todo, noting its ID,
requesting deletion with that ID, and verifying the todo no longer exists in
the list.

**Acceptance Scenarios**:

1. **Given** the todo list contains a todo with ID 1, **When** the user requests
   to delete todo with ID 1, **Then** the todo is removed from memory and the
   user receives a confirmation message.

2. **Given** the todo list contains multiple todos, **When** the user deletes
   one todo by ID, **Then** only that specific todo is removed and all other
   todos remain unchanged.

---

### User Story 2 - Delete Non-Existent Todo (Priority: P2)

As a user, I want to receive clear feedback when I try to delete a todo that
does not exist so that I know my action was unsuccessful and why.

**Why this priority**: Error handling for invalid operations is essential for
user experience but requires the core delete functionality first.

**Independent Test**: Can be fully tested by requesting deletion of an ID that
does not exist and verifying an appropriate error message is displayed.

**Acceptance Scenarios**:

1. **Given** the todo list is empty, **When** the user requests to delete todo
   with ID 1, **Then** the system displays an error message indicating no todo
   with that ID exists.

2. **Given** the todo list contains todos with IDs 1 and 2, **When** the user
   requests to delete todo with ID 99, **Then** the system displays an error
   message and the existing todos remain unchanged.

---

### User Story 3 - Invalid ID Input (Priority: P3)

As a user, I want to receive clear feedback when I enter an invalid ID format
so that I can correct my input and retry.

**Why this priority**: Input validation improves robustness but the core delete
and existence-check flows must work first.

**Independent Test**: Can be fully tested by entering invalid inputs (non-integer,
negative, empty) and verifying validation error messages appear.

**Acceptance Scenarios**:

1. **Given** the application is running, **When** the user enters a non-integer
   value like "abc" as the ID, **Then** the system displays a validation error
   and allows retry.

2. **Given** the application is running, **When** the user enters a negative
   number like -5 as the ID, **Then** the system displays a validation error
   explaining IDs must be positive integers.

3. **Given** the application is running, **When** the user enters an empty
   value for the ID, **Then** the system displays an error requiring a valid ID.

---

### Edge Cases

- What happens when the user deletes the last remaining todo?
  **Assumption**: Delete succeeds; list becomes empty; no special handling needed.
- What happens when the user enters ID 0?
  **Assumption**: Treat as invalid; IDs start from 1 per Add Todo spec.
- What happens when the user enters an extremely large ID number?
  **Assumption**: Accept and check existence; will fail with "not found" error.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST allow users to delete a todo by specifying its ID.
- **FR-002**: System MUST remove the specified todo from in-memory storage.
- **FR-003**: System MUST display a confirmation message after successful
  deletion including the deleted todo's title.
- **FR-004**: System MUST validate that the provided ID is a positive integer.
- **FR-005**: System MUST validate that a todo with the specified ID exists
  before attempting deletion.
- **FR-006**: System MUST display a clear error message when the ID is invalid
  (non-integer, negative, zero, or empty).
- **FR-007**: System MUST display a clear error message when no todo with the
  specified ID exists.
- **FR-008**: System MUST allow the user to retry after any validation error
  without restarting the application.
- **FR-009**: System MUST NOT affect other todos when deleting a specific todo.

### Key Entities

- **Todo**: The task item to be deleted. Referenced by unique integer ID.
  Contains: id, title, description, completed status.

- **ValidationResult**: Outcome of ID validation. Contains:
  - Success indicator (boolean)
  - Error messages (list of strings)
  - Validated ID (integer, if valid)

- **DeleteResult**: Outcome of delete operation. Contains:
  - Success indicator (boolean)
  - Deleted todo information (if successful)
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
DeleteTodo Skill
```

### Layer Responsibilities

- **UserInterface**: Prompts user for todo ID, displays confirmation or error
  messages. MUST NOT contain business logic or access storage directly.
- **TodoManager**: Orchestrates the delete flow - requests ID validation,
  checks existence via StateManager, delegates deletion to DeleteTodo skill,
  updates StateManager.
- **ValidationAgent**: Validates ID format (positive integer), returns
  structured ValidationResult. Reuses validation logic from Add Todo.
- **StateManager**: Maintains current in-memory todo list, provides existence
  checks, persists updated list after deletion.
- **DeleteTodo Skill**: Removes a todo from the list by ID. Stateless and pure -
  receives validated ID and current todos list, returns updated list without
  the deleted item.

### Skill Definition - DeleteTodo

**Responsibility**: Remove a todo from the in-memory list by ID.

**Inputs**: id (int), todos (list[Todo])

**Outputs**: updated_todos (list[Todo]) - the list without the deleted todo

**Preconditions**: ID has been validated and existence confirmed.

**Postconditions**: The returned list does not contain a todo with the
specified ID.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can delete a todo in under 5 seconds from prompt to
  confirmation.
- **SC-002**: 100% of valid delete requests (existing ID) result in the todo
  being removed from memory.
- **SC-003**: 100% of invalid ID formats are rejected with clear error messages
  before any deletion attempt.
- **SC-004**: 100% of requests to delete non-existent IDs display appropriate
  "not found" error messages.
- **SC-005**: Deleting one todo never affects other todos in the list.
- **SC-006**: Users can retry after any error without restarting the application.

## Assumptions

- IDs are positive integers starting from 1 (consistent with Add Todo spec).
- Zero and negative numbers are invalid IDs.
- The ValidationAgent from Add Todo can be extended/reused for ID validation.
- Deletion is permanent within the session (no undo in Phase I).
- Memory constraints are not a concern for Phase I.

## Non-Goals

- Batch deletion (deleting multiple todos at once)
- Undo/restore functionality
- Soft delete or trash/archive
- Data persistence (excluded from Phase I per Constitution)
- Confirmation prompts before deletion ("Are you sure?")

## Future Compatibility Notes

- DeleteTodo skill returns a new list rather than mutating in place, supporting
  future immutable state patterns and event sourcing.
- Existence checking is centralized in StateManager to support future database
  queries with existence checks.
- ValidationAgent is shared with Add Todo and designed for extension to other
  operations (Update, Toggle).
- Error result structures support future detailed error codes for API responses.
