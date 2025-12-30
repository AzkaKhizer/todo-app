"""
ValidationAgent subagent - Centralized input validation.

Validates user inputs and returns structured ValidationResult objects.
Never raises exceptions for validation failures.
"""
from __future__ import annotations

from typing import Any, TYPE_CHECKING

from src.models.results import ValidationResult

if TYPE_CHECKING:
    from src.subagents.state_manager import StateManager


class ValidationAgent:
    """Centralized input validation.

    Provides validation methods for all todo operations.
    Returns ValidationResult objects instead of raising exceptions.
    """

    def validate_title(self, title: str | None) -> ValidationResult:
        """Validate todo title.

        Rules:
            - Required (not None)
            - Non-empty after trimming
            - Not whitespace-only

        Args:
            title: The title to validate

        Returns:
            ValidationResult indicating success or failure with error messages
        """
        if title is None:
            return ValidationResult.failure("Title is required")

        if len(title) == 0:
            return ValidationResult.failure("Title cannot be empty")

        if title.strip() == "":
            return ValidationResult.failure("Title cannot be only whitespace")

        return ValidationResult.success(title.strip())

    def validate_id(self, id: Any) -> ValidationResult:
        """Validate todo ID for operations.

        Rules:
            - Required (not None)
            - Integer type
            - Positive (> 0)

        Args:
            id: The ID to validate

        Returns:
            ValidationResult indicating success or failure with error messages
        """
        if id is None:
            return ValidationResult.failure("ID is required")

        if not isinstance(id, int):
            return ValidationResult.failure("ID must be a number")

        if id <= 0:
            return ValidationResult.failure("ID must be a positive number")

        return ValidationResult.success(id)

    def validate_id_exists(
        self,
        id: int,
        state_manager: StateManager
    ) -> ValidationResult:
        """Validate ID exists in storage.

        Rules:
            - ID must exist in StateManager

        Args:
            id: The ID to check (assumed already validated as positive int)
            state_manager: The StateManager to check against

        Returns:
            ValidationResult indicating success or failure with error messages
        """
        if not state_manager.exists(id):
            return ValidationResult.failure(f"Todo with ID {id} not found")

        return ValidationResult.success(id)

    def validate_create_input(
        self,
        title: str | None,
        description: str | None
    ) -> ValidationResult:
        """Validate input for creating a todo.

        Validates that title is valid. Description can be None or empty.

        Args:
            title: The title to validate
            description: The description (can be None or empty)

        Returns:
            ValidationResult with validated data dict if successful
        """
        title_result = self.validate_title(title)
        if not title_result.is_valid:
            return title_result

        # Description is optional, normalize None to empty string
        validated_description = description if description is not None else ""

        return ValidationResult.success({
            "title": title_result.validated_data,
            "description": validated_description
        })

    def validate_update_input(
        self,
        id: Any,
        title: str | None,
        description: str | None,
        state_manager: StateManager
    ) -> ValidationResult:
        """Validate input for updating a todo.

        Validates ID format, existence, and optional title if provided.

        Args:
            id: The ID to validate
            title: The new title (None to keep existing)
            description: The new description (None to keep existing)
            state_manager: The StateManager to check existence

        Returns:
            ValidationResult with validated data dict if successful
        """
        # Validate ID format
        id_result = self.validate_id(id)
        if not id_result.is_valid:
            return id_result

        # Validate ID exists
        exists_result = self.validate_id_exists(id, state_manager)
        if not exists_result.is_valid:
            return exists_result

        # Validate title if provided (not None)
        validated_title = None
        if title is not None:
            title_result = self.validate_title(title)
            if not title_result.is_valid:
                return title_result
            validated_title = title_result.validated_data

        return ValidationResult.success({
            "id": id,
            "title": validated_title,
            "description": description
        })
