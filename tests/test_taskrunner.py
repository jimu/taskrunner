import subprocess
from unittest.mock import MagicMock, patch

from taskrunner.presenter import BasicPresenter
from taskrunner.taskrunner import TaskRunner


class TestTaskRunner:
    """Test cases for TaskRunner class."""

    def setup_method(self):
        """Set up test fixtures."""
        self.mock_presenter = MagicMock(spec=BasicPresenter)
        self.task_runner = TaskRunner(self.mock_presenter)

    def test_version_flag(self):
        """Test --version flag."""
        result = self.task_runner.run(["--version"])
        assert result == 0
        self.mock_presenter.print.assert_called_once_with("Taskrunner v0.1.0")

    def test_help_special_function(self):
        """Test help special function."""
        result = self.task_runner.run(["help"])
        assert result == 0
        self.mock_presenter.print.assert_called_once()
        call_args = self.mock_presenter.print.call_args[0][0]
        assert "Taskrunner v0.1.0" in call_args
        assert "USAGE:" in call_args

    def test_diag_special_function(self):
        """Test diag special function."""
        result = self.task_runner.run(["diag"])
        assert result == 0

    def test_list_special_function(self):
        """Test list special function."""
        with patch("taskrunner.taskrunner.Config") as mock_config_class:
            mock_config = MagicMock()
            mock_config.tasks = {
                "catfood": {"arguments": "+catfood", "description": "Feed cat"},
                "litter": "+litter Clean",
            }
            mock_config_class.return_value = mock_config

            task_runner = TaskRunner(self.mock_presenter)
            result = task_runner.run(["list"])
            assert result == 0
            self.mock_presenter.list_tasks.assert_called_once_with(mock_config.tasks)

    def test_list_special_function_empty_tasks(self):
        """Test list special function with no tasks."""
        with patch("taskrunner.taskrunner.Config") as mock_config_class:
            mock_config = MagicMock()
            mock_config.tasks = {}
            mock_config_class.return_value = mock_config

            task_runner = TaskRunner(self.mock_presenter)
            result = task_runner.run(["list"])
            assert result == 0
            # When tasks are empty, it prints a message and returns without calling list_tasks
            self.mock_presenter.print.assert_called_once_with("No tasks found in config")

    def test_no_args_shows_help(self):
        """Test that no arguments shows help and returns error."""
        result = self.task_runner.run([])
        assert result == 1
        self.mock_presenter.print.assert_called_once()

    def test_task_not_found_error(self):
        """Test error when task is not found in config."""
        with patch("taskrunner.taskrunner.Config") as mock_config_class:
            mock_config = MagicMock()
            mock_config.tasks = {"catfood": "+catfood"}
            mock_config_class.return_value = mock_config

            task_runner = TaskRunner(self.mock_presenter)
            result = task_runner.run(["nonexistent"])
            assert result == 1
            self.mock_presenter.print_error.assert_called_once_with("Task 'nonexistent' not found in config")

    def test_task_execution_dry_run(self):
        """Test task execution in dry run mode."""
        with patch("taskrunner.taskrunner.Config") as mock_config_class:
            mock_config = MagicMock()
            mock_config.tasks = {"catfood": "+catfood Fed cat"}
            mock_config.get_merged_arguments.return_value = ["task", "+catfood", "Fed", "cat"]
            mock_config_class.return_value = mock_config

            task_runner = TaskRunner(self.mock_presenter)
            result = task_runner.run(["--dry-run", "catfood", "extra"])
            assert result == 0
            mock_config.get_merged_arguments.assert_called_once_with("catfood", ["extra"])
            self.mock_presenter.print.assert_called_once_with("Would run: task +catfood Fed cat")

    def test_task_execution_verbose(self):
        """Test task execution in verbose mode."""
        with patch("taskrunner.taskrunner.Config") as mock_config_class:
            mock_config = MagicMock()
            mock_config.tasks = {"catfood": "+catfood Fed cat"}
            mock_config.get_merged_arguments.return_value = ["task", "+catfood", "Fed", "cat"]
            mock_config_class.return_value = mock_config

            with patch("subprocess.run") as mock_subprocess:
                mock_subprocess.return_value = MagicMock(returncode=0)

                task_runner = TaskRunner(self.mock_presenter)
                result = task_runner.run(["--verbose", "catfood", "extra"])
                assert result == 0
                mock_config.get_merged_arguments.assert_called_once_with("catfood", ["extra"])
                self.mock_presenter.print.assert_called_once_with("Would run: task +catfood Fed cat")
                mock_subprocess.assert_called_once_with(["task", "+catfood", "Fed", "cat"], check=True)

    def test_task_execution_success(self):
        """Test successful task execution."""
        with patch("taskrunner.taskrunner.Config") as mock_config_class:
            mock_config = MagicMock()
            mock_config.tasks = {"catfood": "+catfood Fed cat"}
            mock_config.get_merged_arguments.return_value = ["task", "+catfood", "Fed", "cat"]
            mock_config_class.return_value = mock_config

            with patch("subprocess.run") as mock_subprocess:
                mock_subprocess.return_value = MagicMock(returncode=0)

                task_runner = TaskRunner(self.mock_presenter)
                result = task_runner.run(["catfood", "extra"])
                assert result == 0
                mock_config.get_merged_arguments.assert_called_once_with("catfood", ["extra"])
                mock_subprocess.assert_called_once_with(["task", "+catfood", "Fed", "cat"], check=True)

    def test_task_execution_command_failure(self):
        """Test task execution when command fails."""
        with patch("taskrunner.taskrunner.Config") as mock_config_class:
            mock_config = MagicMock()
            mock_config.tasks = {"catfood": "+catfood Fed cat"}
            mock_config.get_merged_arguments.return_value = ["task", "+catfood", "Fed", "cat"]
            mock_config_class.return_value = mock_config

            with patch("subprocess.run") as mock_subprocess:
                mock_subprocess.side_effect = subprocess.CalledProcessError(1, "task")

                task_runner = TaskRunner(self.mock_presenter)
                result = task_runner.run(["catfood"])
                assert result == 1
                self.mock_presenter.print_error.assert_called_once_with("Command failed with exit code 1")

    def test_task_execution_command_not_found(self):
        """Test task execution when command is not found."""
        with patch("taskrunner.taskrunner.Config") as mock_config_class:
            mock_config = MagicMock()
            mock_config.tasks = {"catfood": "+catfood Fed cat"}
            mock_config.get_merged_arguments.return_value = ["nonexistent", "command"]
            mock_config_class.return_value = mock_config

            with patch("subprocess.run") as mock_subprocess:
                mock_subprocess.side_effect = FileNotFoundError()

                task_runner = TaskRunner(self.mock_presenter)
                result = task_runner.run(["catfood"])
                assert result == 1
                self.mock_presenter.print_error.assert_called_once_with(
                    "Task command not found. Is TaskWarrior installed?"
                )

    def test_task_execution_no_command(self):
        """Test task execution when no command is returned."""
        with patch("taskrunner.taskrunner.Config") as mock_config_class:
            mock_config = MagicMock()
            mock_config.tasks = {"catfood": "+catfood Fed cat"}
            mock_config.get_merged_arguments.return_value = []
            mock_config_class.return_value = mock_config

            task_runner = TaskRunner(self.mock_presenter)
            result = task_runner.run(["catfood"])
            assert result == 0
            self.mock_presenter.print.assert_called_once_with("No command to execute")

    def test_parse_args_basic(self):
        """Test basic argument parsing."""
        args = self.task_runner._parse_args(["catfood", "arg1", "arg2"])
        assert args.positional == ["catfood", "arg1", "arg2"]
        assert not args.dry_run
        assert not args.verbose
        assert not args.version

    def test_parse_args_with_flags(self):
        """Test argument parsing with various flags."""
        args = self.task_runner._parse_args(
            ["--dry-run", "--verbose", "--config", "test.yaml", "--color", "--version", "task", "arg1"]
        )
        assert args.positional == ["task", "arg1"]
        assert args.dry_run
        assert args.verbose
        assert args.config == "test.yaml"
        assert args.color
        assert args.version

    def test_special_functions_not_when_multiple_args(self):
        """Test that help/diag/list are not special when not alone."""
        with patch("taskrunner.taskrunner.Config") as mock_config_class:
            mock_config = MagicMock()
            mock_config.tasks = {"help": "+help"}
            mock_config.get_merged_arguments.return_value = ["task", "+help"]
            mock_config_class.return_value = mock_config

            with patch("subprocess.run") as mock_subprocess:
                mock_subprocess.return_value = MagicMock(returncode=0)

                task_runner = TaskRunner(self.mock_presenter)
                result = task_runner.run(["help", "extra"])
                assert result == 0
                mock_config.get_merged_arguments.assert_called_once_with("help", ["extra"])
                mock_subprocess.assert_called_once()
