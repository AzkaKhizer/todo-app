"""
Subagent orchestration components for the Todo application.

Subagents coordinate skills and manage application state:
- StateManager: In-memory storage and ID generation
- ValidationAgent: Centralized input validation
- FormatAgent: Display formatting
- TodoManager: Main orchestrator for all CRUD operations
"""

from src.subagents.state_manager import StateManager
from src.subagents.validation_agent import ValidationAgent
from src.subagents.format_agent import FormatAgent
from src.subagents.todo_manager import TodoManager

__all__ = ["StateManager", "ValidationAgent", "FormatAgent", "TodoManager"]
