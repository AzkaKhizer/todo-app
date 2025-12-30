---
id: 001
title: Update Todo Feature Specification
stage: spec
date: 2025-12-29
surface: agent
model: claude-opus-4-5-20251101
feature: 003-update-todo
branch: 003-update-todo
user: TOSHIBA
command: /sp.specify
labels: ["spec", "update-todo", "phase1", "crud"]
links:
  spec: specs/003-update-todo/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/003-update-todo/spec.md
  - specs/003-update-todo/checklists/requirements.md
tests:
  - N/A
---

## Prompt

```markdown
# Phase I Spec – Update Todo Feature

## Context
This specification belongs to **Phase I** of the "Evolution of Todo" project and MUST strictly follow the Phase I Constitution.

The application is a **Python-based, in-memory, console Todo system** built using **Spec-Driven Development**, **Skills**, and **Subagents**.

Manual coding is not allowed.

---

## User Story
As a user,
I want to update the title and/or description of an existing todo,
so that I can correct or refine task details.

---

## Functional Requirements

1. The system MUST allow updating an existing todo using its ID.
2. The user MAY update:
   - Title
   - Description
3. Fields not provided MUST remain unchanged.
4. The system MUST confirm successful updates.
5. Attempting to update a non-existent todo MUST result in an error message.

---

## Input Requirements
- Todo ID:
  - Required
  - Must be a positive integer
- Title:
  - Optional
  - If provided, must be non-empty after trimming whitespace
- Description:
  - Optional
  - May be empty

---

## Validation Rules

1. ID MUST exist in memory.
2. If a new title is provided, it MUST be valid.
3. Validation MUST be centralized.
4. Validation MUST return structured results.

---

## Architectural Constraints

The update flow MUST follow:

UserInterface
→ TodoManager
→ ValidationAgent
→ StateManager
→ UpdateTodo Skill

Rules:
- UI MUST NOT modify data directly.
- Skills MUST be stateless and deterministic.
- Subagents orchestrate logic.

---

## Skill Definition – UpdateTodo

### Responsibility
Apply updates to an existing Todo object.

### Inputs
- todo: Todo
- new_title: Optional[str]
- new_description: Optional[str]

### Outputs
- updated_todo: Todo

### Preconditions
- Todo exists.
- Inputs have been validated.

### Postconditions
- The todo reflects updated fields.
- Unchanged fields retain original values.

---

## Subagent Responsibilities

### TodoManager
- Retrieves todo by ID.
- Requests validation.
- Delegates update logic to UpdateTodo skill.
- Stores updated todo via StateManager.

### ValidationAgent
- Validates ID existence.
- Validates updated fields.

### StateManager
- Provides todo lookup by ID.
- Persists updated todo in memory.

### UserInterface
- Prompts user for ID and updated fields.
- Displays confirmation or error messages.

---

## Error Handling

- Invalid updates MUST NOT crash the application.
- Clear error feedback MUST be provided.
- User MUST be allowed to retry.

---

## Acceptance Criteria

- Existing todos can be updated by ID.
- Partial updates work correctly.
- Invalid titles are rejected.
- In-memory data reflects updates.
- Constitution rules are respected.

---

## Non-Goals

- Bulk updates
- History/version tracking
- Persistence

## Future Compatibility Notes

- Update logic should support future database models.
- Field-level updates must remain extensible.
```

## Response snapshot

Created specification for "Update Todo" feature at `specs/003-update-todo/spec.md`:

**Branch**: `003-update-todo`

**User Stories**:
- P1: Update Todo Title (core functionality)
- P2: Update Todo Description
- P2: Update Both Title and Description
- P3: Update Non-Existent Todo (error handling)
- P3: Invalid Update Input (validation feedback)

**Functional Requirements**: 12 requirements covering partial updates, validation, preservation of unchanged fields, and error handling.

**Key Entities**: Todo, ValidationResult, UpdateResult

**Success Criteria**: 7 measurable outcomes including update speed, field preservation, and error handling rates.

**Checklist Status**: All 12 quality items PASSED - spec ready for planning.

## Outcome

- Impact: Created complete feature specification following Constitution principles
- Tests: N/A (specification document, not code)
- Files: 2 created (spec.md, checklists/requirements.md)
- Next prompts: `/sp.plan` to create implementation plan for the Update Todo feature
- Reflection: Partial update semantics well-defined; completion status explicitly excluded (Toggle feature)

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): Quality checklist PASS (12/12 items)
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A - specification complete
