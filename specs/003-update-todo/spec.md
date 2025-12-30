# Feature Specification: Update Todo

**Feature Branch**: `003-update-todo`
**Created**: 2025-12-29
**Status**: Draft
**Input**: User description: "Update the title and/or description of an existing todo"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Update Todo Title (Priority: P1)

As a user, I want to update the title of an existing todo so that I can correct
typos or refine the task description to better reflect what needs to be done.

**Why this priority**: Title is the primary identifier users see when viewing
their todo list. Being able to correct or improve titles is essential for
maintaining a useful task list.

**Independent Test**: Can be fully tested by creating a todo, updating only its
title, and verifying the title changed while description and status remain
unchanged.

**Acceptance Scenarios**:

1. **Given** a todo with ID 1 exists with title "Buy grocries", **When** the
   user updates the title to "Buy groceries", **Then** the todo's title is
   changed and the user receives a confirmation showing the updated todo.

2. **Given** a todo exists with a description, **When** the user updates only
   the title, **Then** the description remains unchanged.

---

### User Story 2 - Update Todo Description (Priority: P2)

As a user, I want to update the description of an existing todo so that I can
add or modify additional context for the task.

**Why this priority**: Descriptions provide supplementary detail. Users should
be able to update them independently of titles.

**Independent Test**: Can be fully tested by creating a todo with a description,
updating only the description, and verifying the title remains unchanged.

**Acceptance Scenarios**:

1. **Given** a todo with ID 1 exists with empty description, **When** the user
   updates the description to "Get milk, eggs, and bread", **Then** the
   description is updated and the title remains unchanged.

2. **Given** a todo with a description exists, **When** the user clears the
   description (sets to empty), **Then** the description becomes empty and the
   title remains unchanged.

---

### User Story 3 - Update Both Title and Description (Priority: P2)

As a user, I want to update both the title and description of a todo in a
single operation so that I can efficiently refine task details.

**Why this priority**: Updating multiple fields at once improves efficiency but
relies on the individual field updates working correctly.

**Independent Test**: Can be fully tested by updating both fields simultaneously
and verifying both changes are applied.

**Acceptance Scenarios**:

1. **Given** a todo with ID 1 exists, **When** the user provides both a new
   title and new description, **Then** both fields are updated and the user
   receives confirmation.

---

### User Story 4 - Update Non-Existent Todo (Priority: P3)

As a user, I want to receive clear feedback when I try to update a todo that
does not exist so that I know why my action failed.

**Why this priority**: Error handling for invalid operations improves user
experience but requires core update functionality first.

**Independent Test**: Can be fully tested by attempting to update a non-existent
ID and verifying an appropriate error message is displayed.

**Acceptance Scenarios**:

1. **Given** no todo with ID 99 exists, **When** the user attempts to update
   todo 99, **Then** the system displays an error message indicating the todo
   was not found.

---

### User Story 5 - Invalid Update Input (Priority: P3)

As a user, I want to receive clear feedback when my update input is invalid so
that I can correct it and retry.

**Why this priority**: Input validation improves robustness but the core update
flow must work first.

**Independent Test**: Can be fully tested by entering invalid inputs (invalid
ID format, whitespace-only title) and verifying validation errors appear.

**Acceptance Scenarios**:

1. **Given** the application is running, **When** the user enters a non-integer
   ID like "abc", **Then** the system displays a validation error.

2. **Given** a todo exists, **When** the user attempts to update its title to
   whitespace-only "   ", **Then** the system rejects the update with a
   validation error.

---

### Edge Cases

- What happens when the user provides neither title nor description to update?
  **Assumption**: This is a no-op; the todo remains unchanged and user is
  informed that no changes were made.
- What happens when the new title is identical to the current title?
  **Assumption**: Accept the update; treated as a successful operation even
  though no change occurs.
- What happens when updating the description to empty string?
  **Assumption**: Valid operation; description is cleared.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST allow users to update an existing todo by specifying
  its ID.
- **FR-002**: System MUST allow updating the title field (optional per request).
- **FR-003**: System MUST allow updating the description field (optional per
  request).
- **FR-004**: System MUST preserve unchanged fields when only partial updates
  are provided.
- **FR-005**: System MUST validate that the provided ID is a positive integer.
- **FR-006**: System MUST validate that a todo with the specified ID exists.
- **FR-007**: System MUST validate that any provided title is non-empty after
  trimming whitespace.
- **FR-008**: System MUST allow empty descriptions (clearing the description).
- **FR-009**: System MUST display a confirmation message after successful update
  showing the updated todo.
- **FR-010**: System MUST display a clear error message when validation fails.
- **FR-011**: System MUST allow the user to retry after any error without
  restarting the application.
- **FR-012**: System MUST NOT modify the todo's completion status during update.

### Key Entities

- **Todo**: The task item to be updated. Contains:
  - Unique identifier (integer, immutable)
  - Title (required, non-empty string)
  - Description (optional string, may be empty)
  - Completion status (boolean, not modified by update)

- **ValidationResult**: Outcome of input validation. Contains:
  - Success indicator (boolean)
  - Error messages (list of strings)
  - Validated data (if valid)

- **UpdateResult**: Outcome of update operation. Contains:
  - Success indicator (boolean)
  - Updated todo (if successful)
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
UpdateTodo Skill
```

### Layer Responsibilities

- **UserInterface**: Prompts user for todo ID and fields to update, displays
  confirmation or error messages. MUST NOT contain business logic.
- **TodoManager**: Orchestrates the update flow - requests ID validation,
  retrieves existing todo via StateManager, requests field validation,
  delegates update to UpdateTodo skill, stores updated todo via StateManager.
- **ValidationAgent**: Validates ID format, existence, and field values. Returns
  structured ValidationResult. Reuses validation logic from Add/Delete features.
- **StateManager**: Provides todo lookup by ID, persists updated todo in memory,
  replaces the old todo with updated version.
- **UpdateTodo Skill**: Creates a new Todo with updated fields. Stateless and
  pure - receives existing todo and new field values, returns new Todo with
  changes applied.

### Skill Definition - UpdateTodo

**Responsibility**: Create an updated Todo object with new field values applied.

**Inputs**: todo (Todo), new_title (Optional[str]), new_description (Optional[str])

**Outputs**: updated_todo (Todo) - new Todo object with changes applied

**Preconditions**: Todo exists and all inputs have been validated.

**Postconditions**: Returned Todo has updated fields; unchanged fields retain
original values; original Todo is not mutated.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can update a todo in under 10 seconds from prompt to
  confirmation.
- **SC-002**: 100% of valid update requests result in the specified fields
  being changed.
- **SC-003**: 100% of partial updates preserve unchanged fields correctly.
- **SC-004**: 100% of invalid ID formats are rejected with clear error messages.
- **SC-005**: 100% of requests to update non-existent IDs display appropriate
  "not found" error messages.
- **SC-006**: 100% of invalid title updates (whitespace-only) are rejected with
  clear error messages.
- **SC-007**: Users can retry after any error without restarting the application.

## Assumptions

- IDs are positive integers (consistent with Add/Delete Todo specs).
- The completion status cannot be changed via update; use Toggle feature instead.
- Empty descriptions are valid (clearing description is allowed).
- Whitespace-only titles are invalid (same rule as Add Todo).
- If no fields are provided for update, operation is a no-op with info message.
- ValidationAgent from Add/Delete can be extended for update validation.

## Non-Goals

- Bulk updates (updating multiple todos at once)
- History/version tracking (no audit trail in Phase I)
- Updating completion status (handled by Toggle feature)
- Data persistence (excluded from Phase I per Constitution)
- Undo functionality

## Future Compatibility Notes

- UpdateTodo skill returns a new Todo rather than mutating, supporting future
  immutable state patterns and event sourcing.
- Field-level update pattern is extensible for future fields (priority, due
  date, tags) without changing the skill interface.
- ValidationAgent is shared across all CRUD operations for consistency.
- Update operation preserves todo identity (same ID) for referential integrity.
