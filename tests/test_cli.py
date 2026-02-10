from unittest.mock import MagicMock, patch

from taskrunner.cli import main


class TestCLI:
    """Test cases for the CLI module."""

    def test_main_uses_basic_presenter_without_color(self):
        """Test that main uses BasicPresenter when color is not requested."""
        with (
            patch("taskrunner.cli.TaskRunner") as mock_taskrunner,
            patch("taskrunner.cli.BasicPresenter") as mock_basic_presenter,
        ):
            mock_runner = MagicMock()
            mock_runner.run.return_value = 0
            mock_taskrunner.return_value = mock_runner

            result = main(["help"])

            assert result == 0
            mock_basic_presenter.assert_called_once()
            mock_taskrunner.assert_called_once()
            mock_runner.run.assert_called_once_with(["help"])

    def test_main_uses_rich_presenter_with_color_arg(self):
        """Test that main uses RichPresenter when --color is in args."""
        with (
            patch("taskrunner.cli.TaskRunner") as mock_taskrunner,
            patch("taskrunner.cli.RichPresenter") as mock_rich_presenter,
        ):
            mock_runner = MagicMock()
            mock_runner.run.return_value = 0
            mock_taskrunner.return_value = mock_runner

            result = main(["--color", "list"])

            assert result == 0
            mock_rich_presenter.assert_called_once()
            mock_taskrunner.assert_called_once()
            mock_runner.run.assert_called_once_with(["--color", "list"])

    def test_main_uses_rich_presenter_with_color_in_sys_argv(self):
        """Test that main uses RichPresenter when --color is in sys.argv."""
        with (
            patch("taskrunner.cli.TaskRunner") as mock_taskrunner,
            patch("taskrunner.cli.RichPresenter") as mock_rich_presenter,
            patch("sys.argv", ["taskrunner", "--color", "list"]),
        ):
            mock_runner = MagicMock()
            mock_runner.run.return_value = 0
            mock_taskrunner.return_value = mock_runner

            result = main(["list"])  # args don't contain --color but sys.argv does

            assert result == 0
            mock_rich_presenter.assert_called_once()
            mock_taskrunner.assert_called_once()
            mock_runner.run.assert_called_once_with(["list"])

    def test_main_with_none_args(self):
        """Test main with None args (uses sys.argv)."""
        with (
            patch("taskrunner.cli.TaskRunner") as mock_taskrunner,
            patch("taskrunner.cli.BasicPresenter") as mock_basic_presenter,
        ):
            mock_runner = MagicMock()
            mock_runner.run.return_value = 0
            mock_taskrunner.return_value = mock_runner

            result = main(None)

            assert result == 0
            mock_basic_presenter.assert_called_once()
            mock_taskrunner.assert_called_once()
            mock_runner.run.assert_called_once_with(None)

    def test_main_returns_taskrunner_result(self):
        """Test that main returns the result from TaskRunner.run."""
        with (
            patch("taskrunner.cli.TaskRunner") as mock_taskrunner,
            patch("taskrunner.cli.BasicPresenter") as mock_basic_presenter,
        ):
            mock_runner = MagicMock()
            mock_runner.run.return_value = 42
            mock_taskrunner.return_value = mock_runner

            result = main(["catfood"])

            assert result == 42
            mock_basic_presenter.assert_called_once()
            mock_taskrunner.assert_called_once()
            mock_runner.run.assert_called_once_with(["catfood"])

    def test_main_color_detection_complex(self):
        """Test color detection with various scenarios."""
        test_cases = [
            (["--color", "list"], True),  # color in args
            (["list"], False),  # no color
            ([], False),  # empty args
        ]

        for args, expected_color in test_cases:
            with patch("taskrunner.cli.TaskRunner") as mock_taskrunner, patch("sys.argv", ["taskrunner"]):
                mock_runner = MagicMock()
                mock_runner.run.return_value = 0
                mock_taskrunner.return_value = mock_runner

                # Patch the presenter classes based on expected color
                if expected_color:
                    with patch("taskrunner.cli.RichPresenter") as mock_rich:
                        result = main(args)
                        mock_rich.assert_called_once()
                else:
                    with patch("taskrunner.cli.BasicPresenter") as mock_basic:
                        result = main(args)
                        mock_basic.assert_called_once()

                assert result == 0
