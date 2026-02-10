import os
from typing import Any

import yaml


class Config:
    def __init__(self, config_path: str | None = None) -> None:
        self.config_path = self._find_config_file(config_path)
        self._config_data: dict[str, Any] = {}
        self._load_config()

    def _find_config_file(self, config_path: str | None) -> str | None:
        """Find the config file based on priority order."""
        if config_path:
            return config_path if os.path.exists(config_path) else None

        # Check TASKRUNNERRC environment variable
        env_path = os.environ.get("TASKRUNNERRC")
        if env_path and os.path.exists(env_path):
            return env_path

        # Check $HOME/.taskrunnerrc
        home_path = os.path.expanduser("~/.taskrunnerrc")
        if os.path.exists(home_path):
            return home_path

        return None

    def _load_config(self) -> None:
        """Load configuration from YAML file."""
        if not self.config_path:
            return

        try:
            with open(self.config_path) as f:
                self._config_data = yaml.safe_load(f) or {}
        except (OSError, yaml.YAMLError):
            self._config_data = {}

    @property
    def tasks(self) -> dict[str, Any]:
        """Get all tasks from config (excluding special keys)."""
        return {k: v for k, v in self._config_data.items() if k != "common"}

    def get_task_config(self, task_name: str) -> dict[str, Any] | None:
        """Get configuration for a specific task."""
        task_config = self._config_data.get(task_name)
        if task_config is None:
            return None

        if isinstance(task_config, str):
            return {"arguments": task_config, "description": None}
        elif isinstance(task_config, dict):
            return {"arguments": task_config.get("arguments", ""), "description": task_config.get("description")}
        else:
            return {"arguments": str(task_config), "description": None}

    def get_common_arguments(self) -> list[str]:
        """Get common arguments from config."""
        common_args = self._config_data.get("common", "")
        if isinstance(common_args, str) and common_args:
            return common_args.split()
        return []

    def get_merged_arguments(self, task_name: str, user_args: list[str]) -> list[str]:
        """Merge arguments in order: common -> task -> user."""
        task_config = self.get_task_config(task_name)
        if task_config is None:
            return user_args

        # Start with common arguments
        merged_args = self.get_common_arguments()

        # Add task-specific arguments
        task_args = task_config["arguments"]
        if task_args:
            merged_args.extend(task_args.split())

        # Add user arguments
        merged_args.extend(user_args)

        return merged_args
