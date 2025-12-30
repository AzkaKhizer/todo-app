"""
Domain models and result types for the Todo application.

Exports:
- Todo: Immutable task entity
- ValidationResult: Validation operation outcome
- OperationResult: CRUD operation outcome
- ToggleResult: Toggle operation outcome with status transition
"""

from src.models.todo import Todo
from src.models.results import ValidationResult, OperationResult, ToggleResult

__all__ = ["Todo", "ValidationResult", "OperationResult", "ToggleResult"]
