from __future__ import annotations

from typing import Iterable


class MissingValueDetector:
    """Determines whether a source value represents missing data."""

    def __init__(self, missing_values: Iterable[str]) -> None:
        self.missing_values = {
            self._normalize(value)
            for value in missing_values
        }

    @staticmethod
    def _normalize(value: str) -> str:
        return " ".join(value.strip().lower().split())

    def is_missing(self, value: object) -> bool:
        if value is None:
            return True

        if not isinstance(value, str):
            return False

        normalized = self._normalize(value)

        return normalized in self.missing_values