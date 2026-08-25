from __future__ import annotations

import re
import unicodedata


class TextNormalizer:
    """
    Provides deterministic normalization for textual values.

    The normalizer cleans formatting without attempting to infer
    or invent missing information.
    """

    @staticmethod
    def normalize(value: str | None) -> str | None:
        """
        Normalize a general textual value.

        Rules:
        - None remains None.
        - Empty/whitespace-only strings become None.
        - Unicode is normalized using NFKC.
        - Leading/trailing whitespace is removed.
        - Consecutive whitespace is collapsed.
        - Common spacing around punctuation is normalized.
        """

        if value is None:
            return None

        if not isinstance(value, str):
            raise TypeError(
                f"TextNormalizer expects str or None, got {type(value).__name__}"
            )

        # Unicode compatibility normalization.
        normalized = unicodedata.normalize("NFKC", value)

        # Replace all whitespace sequences with one space.
        normalized = re.sub(r"\s+", " ", normalized)

        # Remove leading/trailing whitespace.
        normalized = normalized.strip()

        # Empty string becomes missing.
        if not normalized:
            return None

        return normalized

    @staticmethod
    def normalize_name(value: str | None) -> str | None:
        """
        Normalize an infrastructure name.

        This intentionally performs only formatting cleanup.
        It does not attempt to rename or enrich the entity.
        """

        normalized = TextNormalizer.normalize(value)

        if normalized is None:
            return None

        # Normalize spacing around common punctuation.
        normalized = re.sub(r"\s*,\s*", ", ", normalized)
        normalized = re.sub(r"\s*-\s*", " - ", normalized)
        normalized = re.sub(r"\s*/\s*", " / ", normalized)

        # Collapse any additional whitespace introduced above.
        normalized = re.sub(r"\s+", " ", normalized).strip()

        return normalized