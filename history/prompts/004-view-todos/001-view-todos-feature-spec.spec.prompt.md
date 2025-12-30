---
id: 001
title: View Todos Feature Specification
stage: spec
date: 2025-12-29
surface: agent
model: claude-opus-4-5-20251101
feature: 004-view-todos
branch: 004-view-todos
user: TOSHIBA
command: /sp.specify
labels: ["spec", "view-todos", "phase1", "read"]
links:
  spec: specs/004-view-todos/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/004-view-todos/spec.md
  - specs/004-view-todos/checklists/requirements.md
tests:
  - N/A
---

## Prompt

```markdown
# Phase I Spec – View Todos Feature

## Context
This specification is part of **Phase I** of the "Evolution of Todo" project and MUST strictly comply with the Phase I Constitution.

The system is a **Python-based, in-memory, console Todo application** developed using **Spec-Driven Development**, **Skills**, and **Subagents**.

Manual coding is not permitted.

---

## User Story
As a user,
I want to view a list of all todos with their details,
so that I can see what tasks exist and their current status.

---

## Functional Requirements

1. The system MUST display all todos currently in memory.
2. Each displayed todo MUST include:
   - ID
   - Title
   - Description (if present)
   - Completion status
3. Todos MUST be shown in a consistent, readable format.
4. If no todos exist, the system MUST inform the user.

---

## Input Requirements

- No user input is required beyond selecting the view option.

---

## Architectural Constraints

The view flow MUST follow:
UserInterface
→ TodoManager
→ StateManager
→ FormatAgent
→ FormatTodo Skill

Rules:
- UI MUST NOT format domain objects directly.
- Formatting MUST be centralized and reusable.
- Skills MUST be stateless.

---

## Skill Definition – FormatTodo

### Responsibility
Convert a Todo domain object into a user-friendly string.

### Inputs
- todo: Todo

### Outputs
- formatted_string: str

### Preconditions
- Todo object exists.

### Postconditions
- A readable string representation is produced.

---

## Subagent Responsibilities

### TodoManager
- Requests all todos from StateManager.
- Delegates formatting to FormatAgent.

### StateManager
- Provides the current in-memory todo list.

### FormatAgent
- Applies formatting logic using FormatTodo skill.

### UserInterface
- Displays formatted todos to the user.

---

## Error Handling

- Viewing todos MUST NOT cause errors.
- Empty lists MUST be handled gracefully.

---

## Acceptance Criteria

- All todos are displayed correctly.
- Completed and incomplete todos are distinguishable.
- No todos results in a clear message.
- No persistence is used.
- Constitution rules are respected.

---

## Future Compatibility Notes

- Formatting logic should support future output formats (web, API, AI).
```

## Response snapshot

Created specification for "View Todos" feature at `specs/004-view-todos/spec.md`:

**Branch**: `004-view-todos`

**User Stories**:
- P1: View All Todos (core functionality)
- P2: View Empty List (empty state handling)
- P3: View Todo with Long Content (formatting edge cases)

**Functional Requirements**: 8 requirements covering display, formatting, empty state, and ordering.

**Key Entities**: Todo, FormattedTodo, TodoListView

**Success Criteria**: 6 measurable outcomes including response time, completeness, and error-free operation.

**Checklist Status**: All 12 quality items PASSED - spec ready for planning.

## Outcome

- Impact: Created complete feature specification following Constitution principles
- Tests: N/A (specification document, not code)
- Files: 2 created (spec.md, checklists/requirements.md)
- Next prompts: `/sp.plan` to create implementation plan for the View Todos feature
- Reflection: View is a read-only operation; introduces FormatAgent and FormatTodo skill for output formatting

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): Quality checklist PASS (12/12 items)
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A - specification complete
