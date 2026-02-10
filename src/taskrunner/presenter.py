import sys
from abc import ABC, abstractmethod
from typing import Any

try:
    import rich.console as rich_console
    import rich.table as rich_table

    RICH_AVAILABLE = True
except ImportError:
    RICH_AVAILABLE = False
    rich_console = None
    rich_table = None


class Presenter(ABC):
    """Base presenter interface for output formatting."""

    @abstractmethod
    def print(self, message: str) -> None:
        """Print a message."""
        pass

    @abstractmethod
    def print_error(self, message: str) -> None:
        """Print an error message."""
        pass

    @abstractmethod
    def list_tasks(self, tasks: dict[str, Any]) -> None:
        """List tasks in the appropriate format."""
        pass


class BasicPresenter(Presenter):
    """Basic presenter that outputs plain text."""

    def print(self, message: str) -> None:
        print(message)

    def print_error(self, message: str) -> None:
        print(message, file=sys.stderr)

    def list_tasks(self, tasks: dict[str, Any]) -> None:
        """List tasks as plain text."""
        for task_name, task_config in tasks.items():
            if isinstance(task_config, dict) and task_config.get("description"):
                print(f"  - {task_name} ({task_config['description']})")
            else:
                print(f"  - {task_name}")


class RichPresenter(Presenter):
    """Rich presenter that uses Rich library for colored output."""

    def __init__(self) -> None:
        if RICH_AVAILABLE and rich_console and rich_table:
            self.console = rich_console.Console()
            self.Table = rich_table.Table
        else:
            # Fallback to basic presenter if Rich is not available
            self.console = None
            self.Table = None

    def print(self, message: str) -> None:
        if self.console:
            # Handle Rich markup if present
            self.console.print(message)
        else:
            print(message)

    def print_error(self, message: str) -> None:
        if self.console:
            self.console.print(f"[red]{message}[/red]")
        else:
            print(message, file=sys.stderr)

    def list_tasks(self, tasks: dict[str, Any]) -> None:
        """List tasks as a Rich table."""
        if not self.console or not self.Table:
            # Fallback to basic list
            basic = BasicPresenter()
            basic.list_tasks(tasks)
            return

        # Create table
        table = self.Table(title="Tasks")
        table.add_column("Task", style="bold", justify="left")
        table.add_column("Description", style="dim", justify="left")

        for task_name, task_config in tasks.items():
            if isinstance(task_config, dict) and task_config.get("description"):
                description = task_config["description"]
            else:
                description = ""

            table.add_row(task_name, description)

        self.console.print()
        self.console.print(table)
