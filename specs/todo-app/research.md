# Research: Phase I Todo Application

**Date**: 2025-12-29
**Status**: Complete

## Technology Decisions

### 1. Python Version

**Decision**: Python 3.13+

**Rationale**:
- Latest stable Python with best type hint support
- dataclasses and typing module are mature
- No external dependencies needed
- Cross-platform console support built-in

**Alternatives Considered**:
- Python 3.11: Viable but 3.13 offers better typing features
- Python 3.12: Also viable, 3.13 is latest stable

---

### 2. Data Structures

**Decision**: Use dataclasses for domain models

**Rationale**:
- Built-in to Python, no dependencies
- Immutability via `frozen=True`
- Automatic `__init__`, `__repr__`, `__eq__`
- Type annotations are first-class
- Easy to extend for future phases

**Alternatives Considered**:
- NamedTuple: Less flexible for optional fields
- Pydantic: External dependency, overkill for Phase I
- Plain classes: More boilerplate, less type safety

---

### 3. In-Memory Storage

**Decision**: List[Todo] with dict index for O(1) lookup

**Rationale**:
- Simple, no dependencies
- List preserves insertion order (ID order)
- Dict provides fast lookup by ID
- Easy to replace with database in future phases

**Alternatives Considered**:
- Pure list with linear search: Slower for lookups
- OrderedDict: Unnecessary complexity
- SQLite in-memory: Violates "no persistence" rule interpretation

---

### 4. ID Generation

**Decision**: Incrementing integer counter in StateManager

**Rationale**:
- Simple, deterministic
- Easy to understand and debug
- Single authority (StateManager) per Constitution
- Extensible to UUID or database auto-increment later

**Alternatives Considered**:
- UUID: Overkill for Phase I, harder to type
- Timestamp-based: Potential collisions, harder to test
- Random: Non-deterministic, violates testability principle

---

### 5. Validation Approach

**Decision**: Return ValidationResult objects, never raise exceptions

**Rationale**:
- Follows spec requirement for "structured results"
- Makes error handling explicit and testable
- Allows multiple errors to be collected
- Consistent with Constitution VII (graceful error handling)

**Alternatives Considered**:
- Raise exceptions: Harder to collect multiple errors
- Return tuples: Less explicit, harder to extend
- Use Optional: Can't convey error messages

---

### 6. Immutability Pattern

**Decision**: Skills return new objects, never mutate inputs

**Rationale**:
- Follows Constitution VI (immutable where possible)
- Supports future event sourcing
- Makes debugging easier (state never changes unexpectedly)
- Enables future undo/redo functionality

**Alternatives Considered**:
- In-place mutation: Simpler but violates immutability principle
- Copy-on-write: Same result, more complex implementation

---

### 7. Console Interface

**Decision**: Simple text menu with numbered options

**Rationale**:
- Familiar UX pattern
- No external dependencies
- Easy to test manually
- Works on all terminals

**Alternatives Considered**:
- Rich/Textual: External dependency, overkill
- Click: External dependency, not needed for simple menu
- argparse: Better for CLI, not interactive menu

---

### 8. Error Messages

**Decision**: User-friendly messages with clear action guidance

**Rationale**:
- Follows Constitution VII (graceful error handling)
- Improves user experience
- Easy to internationalize in future phases

**Format**: `"Error: {what went wrong}. {what to do next}"`

Example: `"Error: Todo with ID 5 not found. Please check the ID and try again."`

---

### 9. Output Formatting

**Decision**: Fixed-width columns with status indicators

**Rationale**:
- Consistent, readable output
- Status clearly visible ([ ] / [x])
- Works in 80-character terminals
- Easy to parse visually

**Format**:
```
ID  | Status | Title                | Description
----|--------|----------------------|------------------------
1   | [ ]    | Buy groceries        | Milk, eggs, bread
2   | [x]    | Call mom             | -
```

---

### 10. Package Structure

**Decision**: Flat module structure under src/

**Rationale**:
- Simple, easy to navigate
- Clear separation by concern (models, skills, subagents, ui)
- No deep nesting for Phase I scope
- Easy to refactor for future phases

**Alternatives Considered**:
- Feature-based structure: Overkill for 5 features
- Domain-driven design: Too complex for Phase I
- Flat everything: Loses organization benefits
