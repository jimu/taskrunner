import argparse
import subprocess

from .config import Config
from .presenter import Presenter


class TaskRunner:
    def __init__(self, presenter: Presenter) -> None:
        self.presenter = presenter
        self.config = Config()
        self.version = "0.1.0"

    def run(self, args: list[str] | None = None) -> int:
        """Main entry point for the task runner."""
        parsed_args = self._parse_args(args)

        # Handle version
        if parsed_args.version:
            self.presenter.print(f"Taskrunner v{self.version}")
            return 0

        # Handle special functions when they're the only argument
        if len(parsed_args.positional) == 1:
            special_func = parsed_args.positional[0]
            if special_func == "help":
                self._show_help()
            elif special_func == "diag":
                self._show_diag()
            elif special_func == "list":
                self._list_tasks()
            else:
                # Not a special function, continue to task execution
                return self._handle_task_execution(parsed_args)
            return 0

        # If no positional args, show help
        if not parsed_args.positional:
            self._show_help()
            return 1

        return self._handle_task_execution(parsed_args)

    def _handle_task_execution(self, parsed_args: argparse.Namespace) -> int:
        """Handle task execution with given parsed arguments."""
        task_name = parsed_args.positional[0]
        user_args = parsed_args.positional[1:]

        if task_name not in self.config.tasks:
            self.presenter.print_error(f"Task '{task_name}' not found in config")
            return 1

        return self._execute_task(task_name, user_args, parsed_args.dry_run, parsed_args.verbose)

    def _parse_args(self, args: list[str] | None = None) -> argparse.Namespace:
        """Parse command line arguments."""
        parser = argparse.ArgumentParser(
            prog="taskrunner",
            description="A Python-based task runner with YAML configuration",
            add_help=False,  # We handle help manually
        )

        parser.add_argument("-h", "--help", action="store_true", help="Show help message")
        parser.add_argument("-c", "--config", help="Config file location")
        parser.add_argument("-n", "--dry-run", action="store_true", help="Don't execute any commands")
        parser.add_argument("-v", "--verbose", action="store_true", help="Print commands before running them")
        parser.add_argument("-V", "--version", action="store_true", help="Print version")
        parser.add_argument("--color", action="store_true", help="Use colored output")

        parser.add_argument("positional", nargs="*", help="Positional arguments")

        return parser.parse_args(args)

    def _show_help(self) -> None:
        """Display help message."""
        help_text = f"""Taskrunner v{self.version}

USAGE:
    taskrunner [OPTIONS] [TASK_NAME] [USER_ARGS...]

OPTIONS:
    -h, --help          Show this help message
    -c, --config FILE   Specify config file location
    -n, --dry-run       Don't execute any commands
    -v, --verbose       Print commands before running them
    -V, --version       Print version
    --color             Use colored output

SPECIAL FUNCTIONS (when used as the only argument):
    help    Show this help message
    diag    Show version and config file location
    list    List all available tasks

EXAMPLES:
    taskrunner -v catfood 53g dry food
    taskrunner list
    taskrunner list --color
"""

        self.presenter.print(help_text)

    def _show_diag(self) -> None:
        """Display diagnostic information."""
        config_path = self.config.config_path or "Not found"
        self.presenter.print(f"Taskrunner v{self.version}")
        self.presenter.print(f"Config file location: {config_path}")

    def _list_tasks(self) -> None:
        """List all available tasks."""
        tasks = self.config.tasks
        if not tasks:
            self.presenter.print("No tasks found in config")
            return

        self.presenter.print(f"Taskrunner v{self.version}")
        self.presenter.list_tasks(tasks)

    def _execute_task(self, task_name: str, user_args: list[str], dry_run: bool, verbose: bool) -> int:
        """Execute a task with the given arguments."""
        command = self.config.get_merged_arguments(task_name, user_args)

        if not command:
            self.presenter.print("No command to execute")
            return 0

        if verbose or dry_run:
            self.presenter.print(f"Would run: {' '.join(command)}")

        if dry_run:
            return 0

        try:
            result = subprocess.run(command, check=True)
            return result.returncode
        except subprocess.CalledProcessError as e:
            self.presenter.print_error(f"Command failed with exit code {e.returncode}")
            return e.returncode
        except FileNotFoundError:
            self.presenter.print_error("Task command not found. Is TaskWarrior installed?")
            return 1
