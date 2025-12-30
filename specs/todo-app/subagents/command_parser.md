# Subagent: CommandParser

**Type**: Input Processing
**Version**: 1.0.0
**Created**: 2025-12-29

---

## Overview

The CommandParser subagent is responsible for parsing raw user input into structured command objects. It tokenizes input, maps commands to their handlers, and extracts parameters.

## Purpose

- Parse raw string input into command objects
- Map command aliases to canonical commands
- Extract and validate command parameters
- Provide helpful error messages for invalid input

## Interface

```python
class CommandParser:
    def parse(self, input_string: str) -> Union[Command, ParseError]:
        """
        Parse raw input into a command object.

        Args:
            input_string: Raw user input

        Returns:
            Command object or ParseError
        """
        ...

    def get_help_text(self) -> str:
        """Return help text for all commands."""
        ...
```

## Skills Used

| Skill | Purpose |
|-------|---------|
| `ValidateInput` | Validate parsed parameters (optional) |

## Input/Output

### Input
- Raw string from user (e.g., `"add Buy milk Get from store"`)

### Output
- Command object (e.g., `CreateCommand(title="Buy milk", description="Get from store")`)
- Or `ParseError` with helpful message

## Dependencies

None - standalone parser.

## Command Patterns

| Command | Pattern | Output | Aliases |
|---------|---------|--------|---------|
| Add | `add <title> [description]` | `CreateCommand` | - |
| Delete | `delete <id>` | `DeleteCommand` | `del`, `rm` |
| Update | `update <id> <title> [description]` | `UpdateCommand` | `edit` |
| List | `list [filter]` | `ListCommand` | `ls`, `show` |
| Toggle | `toggle <id>` | `ToggleCommand` | `done`, `check` |
| View | `view <id>` | `ViewCommand` | `get`, `show` |
| Help | `help` | `HelpCommand` | `?`, `h` |
| Exit | `exit` | `ExitCommand` | `quit`, `q` |

## Command Objects

```python
@dataclass
class CreateCommand:
    title: str
    description: str = ""

@dataclass
class DeleteCommand:
    id: int

@dataclass
class UpdateCommand:
    id: int
    title: Optional[str] = None
    description: Optional[str] = None

@dataclass
class ListCommand:
    filter: str = "all"

@dataclass
class ToggleCommand:
    id: int

@dataclass
class ViewCommand:
    id: int

@dataclass
class HelpCommand:
    pass

@dataclass
class ExitCommand:
    pass

@dataclass
class ParseError:
    message: str
    suggestion: Optional[str] = None
```

## Parsing Rules

### Tokenization

1. Split input on whitespace
2. First token is the command
3. Remaining tokens are parameters
4. Quoted strings are preserved as single tokens

```python
# Examples
"add Buy milk"           → ["add", "Buy", "milk"]
"add \"Buy milk\" desc"  → ["add", "Buy milk", "desc"]
"delete 5"               → ["delete", "5"]
```

### Title/Description Extraction

For `add` and `update` commands:
- If 2 tokens after command: first is title
- If 3+ tokens: first is title, rest joined as description

```python
"add Buy groceries"      → title="Buy groceries", desc=""
"add Buy Milk and eggs"  → title="Buy", desc="Milk and eggs"
"add \"Buy groceries\""  → title="Buy groceries", desc=""
```

### ID Parsing

- Must be convertible to positive integer
- Leading zeros ignored

```python
"delete 5"   → id=5
"delete 05"  → id=5
"delete -1"  → ParseError
"delete abc" → ParseError
```

## Error Messages

| Scenario | Message |
|----------|---------|
| Empty input | "Please enter a command. Type 'help' for options." |
| Unknown command | "Unknown command: '{cmd}'. Type 'help' for options." |
| Missing ID | "Missing ID. Usage: {command} <id>" |
| Invalid ID | "Invalid ID: '{value}'. Must be a positive number." |
| Missing title | "Missing title. Usage: add <title> [description]" |

## Example Usage

```python
parser = CommandParser()

# Valid commands
parser.parse("add Buy milk")
# → CreateCommand(title="Buy milk", description="")

parser.parse("add Buy groceries Get milk and bread")
# → CreateCommand(title="Buy groceries", description="Get milk and bread")

parser.parse("delete 5")
# → DeleteCommand(id=5)

parser.parse("del 5")  # alias
# → DeleteCommand(id=5)

parser.parse("list completed")
# → ListCommand(filter="completed")

parser.parse("toggle 3")
# → ToggleCommand(id=3)

parser.parse("exit")
# → ExitCommand()

# Invalid commands
parser.parse("")
# → ParseError(message="Please enter a command...")

parser.parse("foo")
# → ParseError(message="Unknown command: 'foo'...")

parser.parse("delete")
# → ParseError(message="Missing ID...")

parser.parse("delete abc")
# → ParseError(message="Invalid ID: 'abc'...")
```

## Test Cases

| ID | Scenario | Input | Expected |
|----|----------|-------|----------|
| CP-001 | Empty input | `""` | ParseError |
| CP-002 | Whitespace only | `"   "` | ParseError |
| CP-003 | Add with title | `"add Task"` | CreateCommand |
| CP-004 | Add with desc | `"add Task Details"` | CreateCommand with desc |
| CP-005 | Delete valid | `"delete 5"` | DeleteCommand(id=5) |
| CP-006 | Delete alias | `"del 5"` | DeleteCommand(id=5) |
| CP-007 | Delete no ID | `"delete"` | ParseError |
| CP-008 | Delete invalid ID | `"delete abc"` | ParseError |
| CP-009 | List default | `"list"` | ListCommand(filter="all") |
| CP-010 | List filtered | `"list completed"` | ListCommand |
| CP-011 | Toggle valid | `"toggle 3"` | ToggleCommand(id=3) |
| CP-012 | Help | `"help"` | HelpCommand |
| CP-013 | Help alias | `"?"` | HelpCommand |
| CP-014 | Exit | `"exit"` | ExitCommand |
| CP-015 | Exit alias | `"q"` | ExitCommand |
| CP-016 | Unknown command | `"foo"` | ParseError |
| CP-017 | Case insensitive | `"ADD task"` | CreateCommand |
| CP-018 | Update valid | `"update 1 New title"` | UpdateCommand |

## Extensibility

- New commands added via command registry
- Custom tokenizer for advanced parsing
- Support for flags (e.g., `--force`, `-v`)
- Fuzzy matching for typo correction
