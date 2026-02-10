import sys

from .presenter import BasicPresenter, RichPresenter
from .taskrunner import TaskRunner


def main(args: list[str] | None = None) -> int:
    """Main entry point for the CLI."""
    # Check if color output is requested
    use_color = False
    if (args and "--color" in args) or "--color" in sys.argv[1:]:
        use_color = True

    # Create appropriate presenter
    presenter = RichPresenter() if use_color else BasicPresenter()

    # Create and run task runner
    task_runner = TaskRunner(presenter)
    return task_runner.run(args)


if __name__ == "__main__":
    sys.exit(main())
