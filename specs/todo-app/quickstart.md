# Quickstart Guide: Phase I Todo Application

**Date**: 2025-12-29
**Status**: Complete
**Related**: [plan.md](./plan.md)

---

## Overview

This guide explains how to run and use the Phase I Todo application after implementation.

---

## Prerequisites

- Python 3.13 or higher
- No external dependencies required

---

## Running the Application

```bash
# From the repository root
python -m src.main

# Or directly
python src/main.py
```

---

## Main Menu

When the application starts, you'll see:

```text
╔════════════════════════════════════╗
║         Todo Application           ║
╠════════════════════════════════════╣
║  1. Add Todo                       ║
║  2. View Todos                     ║
║  3. Update Todo                    ║
║  4. Delete Todo                    ║
║  5. Toggle Completion              ║
║  6. Exit                           ║
╚════════════════════════════════════╝

Enter choice (1-6):
```

---

## Operations

### 1. Add Todo

Creates a new todo item.

**Steps:**
1. Select option `1` from the menu
2. Enter a title (required)
3. Enter a description (optional, press Enter to skip)

**Example:**
```text
Enter choice (1-6): 1
Enter title: Buy groceries
Enter description (optional): Milk, eggs, bread

Todo created successfully!
ID: 1 | Title: Buy groceries
```

---

### 2. View Todos

Lists all todo items with their status.

**Example (with todos):**
```text
Enter choice (1-6): 2

ID  | Status | Title                | Description
----|--------|----------------------|------------------------
1   | [ ]    | Buy groceries        | Milk, eggs, bread
2   | [x]    | Call mom             | -
3   | [ ]    | Review code          | Phase I implementation
```

**Example (empty):**
```text
Enter choice (1-6): 2

No todos found.
```

**Status Indicators:**
- `[ ]` = Incomplete
- `[x]` = Complete

---

### 3. Update Todo

Modifies an existing todo's title and/or description.

**Steps:**
1. Select option `3` from the menu
2. Enter the todo ID to update
3. Enter new title (or press Enter to keep existing)
4. Enter new description (or press Enter to keep existing)

**Example:**
```text
Enter choice (1-6): 3
Enter todo ID: 1
Enter new title (Enter to keep current): Get groceries
Enter new description (Enter to keep current):

Todo updated successfully!
ID: 1 | Title: Get groceries
```

---

### 4. Delete Todo

Permanently removes a todo item.

**Steps:**
1. Select option `4` from the menu
2. Enter the todo ID to delete

**Example:**
```text
Enter choice (1-6): 4
Enter todo ID: 2

Todo deleted successfully!
Deleted: Call mom
```

---

### 5. Toggle Completion

Switches a todo between complete and incomplete status.

**Steps:**
1. Select option `5` from the menu
2. Enter the todo ID to toggle

**Example (marking complete):**
```text
Enter choice (1-6): 5
Enter todo ID: 1

Status changed: [ ] → [x]
Todo "Buy groceries" marked as complete.
```

**Example (marking incomplete):**
```text
Enter choice (1-6): 5
Enter todo ID: 1

Status changed: [x] → [ ]
Todo "Buy groceries" marked as incomplete.
```

---

### 6. Exit

Exits the application.

```text
Enter choice (1-6): 6

Goodbye!
```

**Note:** All todos are stored in memory only. Data is lost when the application exits.

---

## Error Handling

The application provides clear error messages:

**Invalid ID:**
```text
Enter todo ID: abc
Error: ID must be a number. Please enter a valid integer.
```

**Todo Not Found:**
```text
Enter todo ID: 999
Error: Todo with ID 999 not found. Please check the ID and try again.
```

**Empty Title:**
```text
Enter title:
Error: Title cannot be empty. Please enter a title.
```

**Invalid Menu Choice:**
```text
Enter choice (1-6): 7
Invalid choice. Please enter a number between 1 and 6.
```

---

## Keyboard Navigation

- Type a number and press `Enter` to select a menu option
- Press `Enter` on optional fields to skip them
- Press `Ctrl+C` to force exit at any time

---

## Limitations (Phase I)

- No data persistence (todos lost on exit)
- No timestamps on todos
- No filtering or sorting options
- No bulk operations
- Single-user only

These features are planned for future phases.

---

## Troubleshooting

**Application won't start:**
- Verify Python 3.13+ is installed: `python --version`
- Ensure you're in the correct directory

**Input not accepted:**
- Make sure to press Enter after each input
- Check for leading/trailing spaces in IDs

**Unexpected behavior:**
- Restart the application for a fresh state
- Report issues following the project guidelines
