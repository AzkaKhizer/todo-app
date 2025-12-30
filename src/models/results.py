"""
Result types for operations in the Todo application.

Provides structured results for validation and CRUD operations,
enabling graceful error handling without exceptions.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class ValidationResult:
    """Result of a validation operation.

    Invariants:
        - If is_valid is True, errors is empty
        - If is_valid is False, errors has at least one message

    Attributes:
        is_valid: Whether validation passed
        errors: List of error messages (empty if valid)
        validated_data: The validated data if valid, None otherwise
    """
    is_valid: bool
    errors: list[str] = field(default_factory=list)
    validated_data: Any = None

    @classmethod
    def success(cls, data: Any = None) -> ValidationResult:
        """Create a successful validation result.

        Args:
            data: The validated data to store

        Returns:
            ValidationResult with is_valid=True and empty errors
        """
        return cls(is_valid=True, errors=[], validated_data=data)

    @classmethod
    def failure(cls, *errors: str) -> ValidationResult:
        """Create a failed validation result with errors.

        Args:
            *errors: One or more error messages

        Returns:
            ValidationResult with is_valid=False and error messages
        """
        return cls(is_valid=False, errors=list(errors), validated_data=None)


@dataclass
class OperationResult:
    """Result of a CRUD operation.

    Attributes:
        success: Whether the operation succeeded
        data: The result data if successful, None otherwise
        error: Error message if failed, None otherwise
    """
    success: bool
    data: Any = None
    error: str | None = None

    @classmethod
    def ok(cls, data: Any) -> OperationResult:
        """Create a successful operation result.

        Args:
            data: The operation result data

        Returns:
            OperationResult with success=True
        """
        return cls(success=True, data=data, error=None)

    @classmethod
    def fail(cls, error: str) -> OperationResult:
        """Create a failed operation result.

        Args:
            error: Error message describing the failure

        Returns:
            OperationResult with success=False
        """
        return cls(success=False, data=None, error=error)


@dataclass
class ToggleResult:
    """Result of a toggle operation with status transition info.

    Captures both the previous and new completion status to enable
    informative confirmation messages.

    Attributes:
        success: Whether the toggle succeeded
        todo: The toggled Todo if successful, None otherwise
        previous_status: The completion status before toggle
        new_status: The completion status after toggle
        error: Error message if failed, None otherwise
    """
    success: bool
    todo: Any = None  # Todo type, using Any to avoid import issues
    previous_status: bool | None = None
    new_status: bool | None = None
    error: str | None = None

    @classmethod
    def ok(cls, todo: Any, previous: bool, new: bool) -> ToggleResult:
        """Create a successful toggle result.

        Args:
            todo: The Todo with toggled status
            previous: The completion status before toggle
            new: The completion status after toggle

        Returns:
            ToggleResult with success=True and status transition
        """
        return cls(
            success=True,
            todo=todo,
            previous_status=previous,
            new_status=new,
            error=None
        )

    @classmethod
    def fail(cls, error: str) -> ToggleResult:
        """Create a failed toggle result.

        Args:
            error: Error message describing the failure

        Returns:
            ToggleResult with success=False
        """
        return cls(
            success=False,
            todo=None,
            previous_status=None,
            new_status=None,
            error=error
        )
