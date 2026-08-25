from __future__ import annotations

from typing import Mapping


class MappingNormalizer:
    """
    Normalizes values using configurable mappings.

    Mapping keys are compared using a normalized lookup representation,
    while the mapped output is returned exactly as configured.
    """

    def __init__(self, mapping: Mapping[str, str]) -> None:
        self.mapping = {
            self._normalize_lookup_key(key): value
            for key, value in mapping.items()
        }

    @staticmethod
    def _normalize_lookup_key(value: str) -> str:
        return " ".join(value.strip().lower().split())

    def normalize(self, value: str | None) -> str | None:
        if value is None:
            return None

        if not isinstance(value, str):
            return value

        cleaned = self._normalize_lookup_key(value)

        if not cleaned:
            return None

        return self.mapping.get(cleaned, value.strip())