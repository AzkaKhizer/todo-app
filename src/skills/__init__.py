"""
Stateless, atomic skills for Todo operations.

All skills are pure functions with no side effects:
- add_todo: Create new Todo entity
- delete_todo: Remove Todo from list
- update_todo: Create updated Todo with new fields
- toggle_completion: Invert completion status
- format_todo: Format Todo for display
"""

from src.skills.add_todo import add_todo
from src.skills.delete_todo import delete_todo
from src.skills.update_todo import update_todo
from src.skills.toggle_todo import toggle_completion
from src.skills.format_todo import format_todo, format_todo_list

__all__ = [
    "add_todo",
    "delete_todo",
    "update_todo",
    "toggle_completion",
    "format_todo",
    "format_todo_list",
]
