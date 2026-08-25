from __future__ import annotations

import json
from pathlib import Path
from typing import Any


class ConfigurationError(Exception):
    """Raised when configuration files cannot be loaded or are invalid."""


class ConfigLoader:
    """Loads normalization rules from JSON configuration files."""

    def __init__(self, config_dir: str | Path = "config") -> None:
        self.config_dir = Path(config_dir)

    def _load_json(self, filename: str) -> dict[str, Any]:
        path = self.config_dir / filename

        if not path.exists():
            raise ConfigurationError(
                f"Configuration file not found: {path}"
            )

        try:
            with path.open("r", encoding="utf-8") as file:
                data = json.load(file)
        except json.JSONDecodeError as exc:
            raise ConfigurationError(
                f"Invalid JSON in configuration file: {path}"
            ) from exc

        if not isinstance(data, dict):
            raise ConfigurationError(
                f"Configuration file must contain a JSON object: {path}"
            )

        return data

    def load_operators(self) -> dict[str, str]:
        data = self._load_json("operators.json")
        return data

    def load_categories(self) -> dict[str, str]:
        data = self._load_json("categories.json")
        return data

    def load_rules(self) -> dict[str, Any]:
        data = self._load_json("rules.json")
        return data