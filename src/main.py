"""
Main entry point for the Phase I Todo Application.

Wires all components together and starts the console interface.
"""
from src.subagents.state_manager import StateManager
from src.subagents.validation_agent import ValidationAgent
from src.subagents.format_agent import FormatAgent
from src.subagents.todo_manager import TodoManager
from src.ui.console import ConsoleUI


def main() -> None:
    """Initialize and run the Todo application.

    Initializes all subagents with dependency injection,
    then starts the console UI main loop.
    """
    # Initialize subagents
    state_manager = StateManager()
    validation_agent = ValidationAgent()
    format_agent = FormatAgent()

    # Initialize orchestrator with dependencies
    todo_manager = TodoManager(
        state_manager=state_manager,
        validation_agent=validation_agent,
        format_agent=format_agent
    )

    # Initialize and run UI
    console_ui = ConsoleUI(todo_manager)
    console_ui.run()


if __name__ == "__main__":
    main()
