---
id: 001
title: Toggle Todo Completion Feature Specification
stage: spec
date: 2025-12-29
surface: agent
model: claude-opus-4-5-20251101
feature: 005-toggle-todo
branch: 005-toggle-todo
user: TOSHIBA
command: /sp.specify
labels: ["spec", "toggle-todo", "phase1", "crud"]
links:
  spec: specs/005-toggle-todo/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/005-toggle-todo/spec.md
  - specs/005-toggle-todo/checklists/requirements.md
tests:
  - N/A
---

## Prompt

```markdown
# Phase I Spec – Toggle Todo Completion Feature

## Context
This specification is part of **Phase I** of the "Evolution of Todo" project and MUST strictly comply with the Phase I Constitution.

The application is a **Python-based, in-memory, console Todo system** developed using **Spec-Driven Development**, **Skills**, and **Subagents**.

Manual coding is not allowed.

---

## User Story
As a user,
I want to mark a todo as complete or incomplete,
so that I can track task progress.

---

## Functional Requirements

1. The system MUST allow toggling the completion status of a todo using its ID.
2. If a todo is incomplete, toggling MUST mark it complete.
3. If a todo is complete, toggling MUST mark it incomplete.
4. The system MUST confirm the updated status to the user.
5. Non-existent IDs MUST be handled gracefully.

---

## Input Requirements

- Todo ID:
  - Required
  - Must be a positive integer

---

## Validation Rules

1. ID MUST be a valid integer.
2. ID MUST exist in memory.
3. Validation MUST be centralized and reusable.
4. Validation MUST return structured results.

---

## Architectural Constraints

The toggle flow MUST follow:

UserInterface
→ TodoManager
→ ValidationAgent
→ StateManager
→ ToggleCompletion Skill

Rules:
- UI MUST NOT change state directly.
- Skills MUST be stateless and deterministic.
- Subagents orchestrate logic.

---

## Skill Definition – ToggleCompletion

### Responsibility
Flip the completion status of a Todo.

### Inputs
- todo: Todo

### Outputs
- updated_todo: Todo

### Preconditions
- Todo exists.
- Input has been validated.

### Postconditions
- Completion status is inverted.

---

## Subagent Responsibilities

### TodoManager
- Retrieves todo by ID.
- Requests validation.
- Delegates toggle logic to ToggleCompletion skill.
- Stores updated todo via StateManager.

### ValidationAgent
- Validates ID existence.

### StateManager
- Provides todo lookup and persists updated state.

### UserInterface
- Prompts user for ID.
- Displays confirmation message.

---

## Error Handling

- Invalid IDs MUST NOT crash the application.
- Clear feedback MUST be shown.
- User MUST be allowed to retry.

---

## Acceptance Criteria

- Todos can be toggled complete/incomplete.
- Status updates are reflected in memory.
- Non-existent IDs produce clear errors.
- Constitution rules are respected.

---

## Non-Goals
- Bulk toggling
- Completion timestamps
- Persistence

## Future Compatibility Notes

- Completion status should be extensible for workflows and analytics.
```

## Response snapshot

Created specification for "Toggle Todo Completion" feature at `specs/005-toggle-todo/spec.md`:

**Branch**: `005-toggle-todo`

**User Stories**:
- P1: Mark Todo as Complete (core functionality)
- P1: Mark Todo as Incomplete (equally important for corrections)
- P2: Toggle Non-Existent Todo (error handling)
- P3: Invalid Toggle Input (validation feedback)

**Functional Requirements**: 11 requirements covering bidirectional toggle, validation, confirmation, and field preservation.

**Key Entities**: Todo, ValidationResult, ToggleResult

**Success Criteria**: 7 measurable outcomes including toggle speed, status inversion, and idempotency.

**Checklist Status**: All 12 quality items PASSED - spec ready for planning.

This is the 5th and final CRUD feature specification for Phase I.

## Outcome

- Impact: Created complete feature specification following Constitution principles
- Tests: N/A (specification document, not code)
- Files: 2 created (spec.md, checklists/requirements.md)
- Next prompts: `/sp.plan` to create implementation plan for the Toggle Todo feature
- Reflection: Toggle is distinct from Update; only affects completion status; idempotent in pairs

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): Quality checklist PASS (12/12 items)
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A - specification complete
