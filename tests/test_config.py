import os
import tempfile
from unittest.mock import patch

import pytest

from taskrunner.config import Config


@pytest.fixture
def temp_config_file():
    """Create a temporary config file for testing."""
    config_content = """
catfood: +catfood Fed cat
litter:
  arguments: +litter Clean litterboxes
  description: "Clean litterboxes once a day"
common: task rc.verbose=blank,header,label,new-uuid rc.context=none
"""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".yaml", delete=False) as f:
        f.write(config_content)
        temp_path = f.name

    yield temp_path

    # Cleanup
    os.unlink(temp_path)


@pytest.fixture
def temp_config_file_no_common():
    """Create a temporary config file without common section."""
    config_content = """
catfood: +catfood Fed cat
litter:
  arguments: +litter Clean litterboxes
  description: "Clean litterboxes once a day"
"""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".yaml", delete=False) as f:
        f.write(config_content)
        temp_path = f.name

    yield temp_path

    # Cleanup
    os.unlink(temp_path)


@pytest.fixture
def empty_config_file():
    """Create an empty temporary config file."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".yaml", delete=False) as f:
        temp_path = f.name

    yield temp_path

    # Cleanup
    os.unlink(temp_path)


class TestConfig:
    """Test cases for the Config class."""

    def test_load_config_with_valid_file(self, temp_config_file):
        """Test loading configuration from a valid file."""
        config = Config(temp_config_file)
        assert config.config_path == temp_config_file
        assert "catfood" in config.tasks
        assert "litter" in config.tasks
        assert "common" not in config.tasks

    def test_load_config_with_nonexistent_file(self):
        """Test loading configuration from a nonexistent file."""
        config = Config("/nonexistent/path.yaml")
        assert config.config_path is None
        assert config.tasks == {}

    def test_load_config_with_empty_file(self, empty_config_file):
        """Test loading configuration from an empty file."""
        config = Config(empty_config_file)
        assert config.config_path == empty_config_file
        assert config.tasks == {}

    def test_find_config_file_priority(self):
        """Test config file discovery priority."""
        # Test with explicit path
        config = Config("/explicit/path.yaml")
        assert config.config_path is None  # File doesn't exist

        # Test with environment variable
        with patch.dict(os.environ, {"TASKRUNNERRC": "/env/path.yaml"}), patch("os.path.exists") as mock_exists:
            mock_exists.return_value = False
            config = Config()
            # Should fallback to checking home directory since env path doesn't exist
            assert config.config_path is None or config.config_path.endswith("/.taskrunnerrc")

    def test_get_task_config_string_format(self, temp_config_file):
        """Test getting task config for string format."""
        config = Config(temp_config_file)
        task_config = config.get_task_config("catfood")

        assert task_config == {"arguments": "+catfood Fed cat", "description": None}

    def test_get_task_config_dict_format(self, temp_config_file):
        """Test getting task config for dict format."""
        config = Config(temp_config_file)
        task_config = config.get_task_config("litter")

        assert task_config == {"arguments": "+litter Clean litterboxes", "description": "Clean litterboxes once a day"}

    def test_get_task_config_nonexistent(self, temp_config_file):
        """Test getting task config for nonexistent task."""
        config = Config(temp_config_file)
        task_config = config.get_task_config("nonexistent")
        assert task_config is None

    def test_get_common_arguments(self, temp_config_file):
        """Test getting common arguments."""
        config = Config(temp_config_file)
        common_args = config.get_common_arguments()

        expected = ["task", "rc.verbose=blank,header,label,new-uuid", "rc.context=none"]
        assert common_args == expected

    def test_get_common_arguments_no_common(self, temp_config_file_no_common):
        """Test getting common arguments when no common section exists."""
        config = Config(temp_config_file_no_common)
        common_args = config.get_common_arguments()
        assert common_args == []

    def test_get_common_arguments_empty_common(self):
        """Test getting common arguments when common is empty."""
        config_content = 'common: ""'
        with tempfile.NamedTemporaryFile(mode="w", suffix=".yaml", delete=False) as f:
            f.write(config_content)
            temp_path = f.name

        try:
            config = Config(temp_path)
            common_args = config.get_common_arguments()
            assert common_args == []
        finally:
            os.unlink(temp_path)

    def test_get_merged_arguments_with_common(self, temp_config_file):
        """Test merging arguments with common arguments."""
        config = Config(temp_config_file)
        merged_args = config.get_merged_arguments("catfood", ["user", "args"])

        expected = [
            "task",
            "rc.verbose=blank,header,label,new-uuid",
            "rc.context=none",
            "+catfood",
            "Fed",
            "cat",
            "user",
            "args",
        ]
        assert merged_args == expected

    def test_get_merged_arguments_without_common(self, temp_config_file_no_common):
        """Test merging arguments without common arguments."""
        config = Config(temp_config_file_no_common)
        merged_args = config.get_merged_arguments("catfood", ["user", "args"])

        expected = ["+catfood", "Fed", "cat", "user", "args"]
        assert merged_args == expected

    def test_get_merged_arguments_no_user_args(self, temp_config_file):
        """Test merging arguments without user arguments."""
        config = Config(temp_config_file)
        merged_args = config.get_merged_arguments("catfood", [])

        expected = ["task", "rc.verbose=blank,header,label,new-uuid", "rc.context=none", "+catfood", "Fed", "cat"]
        assert merged_args == expected

    def test_get_merged_arguments_nonexistent_task(self, temp_config_file):
        """Test merging arguments for nonexistent task."""
        config = Config(temp_config_file)
        merged_args = config.get_merged_arguments("nonexistent", ["user", "args"])

        assert merged_args == ["user", "args"]
