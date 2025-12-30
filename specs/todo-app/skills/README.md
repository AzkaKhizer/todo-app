# Skills

Skills are atomic, reusable capabilities that perform single operations on the Todo domain.

## Core Skills

| Skill | File | Description |
|-------|------|-------------|
| AddTodo | [add_todo.md](./add_todo.md) | Create new todo items |
| DeleteTodo | [delete_todo.md](./delete_todo.md) | Remove todos by ID |
| UpdateTodo | [update_todo.md](./update_todo.md) | Modify existing todos |
| ViewTodos | [view_todos.md](./view_todos.md) | List todos with filtering |
| ToggleCompletion | [toggle_completion.md](./toggle_completion.md) | Toggle complete/incomplete |

## Supporting Skills

| Skill | File | Description |
|-------|------|-------------|
| GetTodoById | [get_todo_by_id.md](./get_todo_by_id.md) | Retrieve single todo |
| ValidateInput | [validate_input.md](./validate_input.md) | Validate against schemas |

## Skill Properties

All skills share these properties:

- **Single Responsibility**: One operation per skill
- **Consistent Interface**: Returns `OperationResult`
- **Validation**: Input validation before processing
- **Error Codes**: Standardized error taxonomy
- **Testable**: Independent test cases defined

## Dependency Graph

```
ValidateInput (standalone)
      │
      ▼
┌─────────────────────────────────────┐
│           Core Skills               │
│  AddTodo  DeleteTodo  UpdateTodo    │
│  ViewTodos  ToggleCompletion        │
└─────────────┬───────────────────────┘
              │
              ▼
       GetTodoById (used by Update, Toggle)
              │
              ▼
       TodoRepository (infrastructure)
```
