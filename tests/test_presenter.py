from io import StringIO
from unittest.mock import MagicMock, patch

from taskrunner.presenter import BasicPresenter, RichPresenter


class TestBasicPresenter:
    """Test cases for the BasicPresenter class."""

    def test_print_message(self):
        """Test printing a regular message."""
        presenter = BasicPresenter()

        with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
            presenter.print("Hello, World!")
            assert mock_stdout.getvalue() == "Hello, World!\n"

    def test_print_error_message(self):
        """Test printing an error message."""
        presenter = BasicPresenter()

        with patch("sys.stderr", new_callable=StringIO) as mock_stderr:
            presenter.print_error("Error occurred")
            assert mock_stderr.getvalue() == "Error occurred\n"

    def test_list_tasks_with_descriptions(self):
        """Test listing tasks with descriptions."""
        presenter = BasicPresenter()
        tasks = {
            "catfood": {"arguments": "+catfood", "description": "Feed the cat"},
            "litter": {"arguments": "+litter", "description": "Clean litter"},
        }

        with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
            presenter.list_tasks(tasks)
            output = mock_stdout.getvalue()
            assert "catfood (Feed the cat)" in output
            assert "litter (Clean litter)" in output

    def test_list_tasks_without_descriptions(self):
        """Test listing tasks without descriptions."""
        presenter = BasicPresenter()
        tasks = {"catfood": "+catfood Fed cat", "litter": "+litter Clean"}

        with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
            presenter.list_tasks(tasks)
            output = mock_stdout.getvalue()
            assert "  - catfood\n" in output
            assert "  - litter\n" in output

    def test_list_tasks_empty(self):
        """Test listing empty tasks."""
        presenter = BasicPresenter()
        tasks = {}

        with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
            presenter.list_tasks(tasks)
            assert mock_stdout.getvalue() == ""


class TestRichPresenter:
    """Test cases for the RichPresenter class."""

    def test_init_rich_presenter(self):
        """Test RichPresenter initialization."""
        with (
            patch("taskrunner.presenter.rich_console") as mock_console_module,
            patch("taskrunner.presenter.rich_table") as mock_table_module,
        ):
            mock_console = MagicMock()
            mock_table = MagicMock()
            mock_console_module.Console.return_value = mock_console
            mock_table_module.Table = mock_table

            presenter = RichPresenter()
            assert presenter.console == mock_console
            assert presenter.Table == mock_table

    def test_print_message(self):
        """Test printing a message with Rich."""
        with patch("taskrunner.presenter.rich_console") as mock_console_module:
            mock_console = MagicMock()
            mock_console_module.Console.return_value = mock_console

            presenter = RichPresenter()
            presenter.print("Hello, World!")

            mock_console.print.assert_called_once_with("Hello, World!")

    def test_print_error_message(self):
        """Test printing an error message with Rich."""
        with patch("taskrunner.presenter.rich_console") as mock_console_module:
            mock_console = MagicMock()
            mock_console_module.Console.return_value = mock_console

            presenter = RichPresenter()
            presenter.print_error("Error occurred")

            mock_console.print.assert_called_once_with("[red]Error occurred[/red]")

    def test_list_tasks(self):
        """Test listing tasks with Rich."""
        with (
            patch("taskrunner.presenter.rich_console") as mock_console_module,
            patch("taskrunner.presenter.rich_table") as mock_table_module,
        ):
            mock_console = MagicMock()
            mock_table = MagicMock()
            mock_console_module.Console.return_value = mock_console
            mock_table_module.Table = mock_table

            presenter = RichPresenter()
            tasks = {"catfood": {"arguments": "+catfood", "description": "Feed the cat"}, "litter": "+litter Clean"}

            presenter.list_tasks(tasks)

            mock_table.assert_called_once_with(title="Tasks")
            mock_table.return_value.add_column.assert_any_call("Task", style="bold", justify="left")
            mock_table.return_value.add_column.assert_any_call("Description", style="dim", justify="left")
            mock_table.return_value.add_row.assert_any_call("catfood", "Feed the cat")
            mock_table.return_value.add_row.assert_any_call("litter", "")
            mock_console.print.assert_called()
