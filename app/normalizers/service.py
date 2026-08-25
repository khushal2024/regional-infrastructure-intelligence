from __future__ import annotations

from app.config import ConfigLoader
from app.models.records import UnitNormalizationResult
from app.normalizers.mapping import MappingNormalizer
from app.normalizers.missing import MissingValueDetector
from app.normalizers.text import TextNormalizer
from app.normalizers.units import UnitNormalizer


class NormalizationService:
    """Provides configuration-driven normalization operations."""

    def __init__(self, config_dir: str = "config") -> None:
        config = ConfigLoader(config_dir)

        self.operator_normalizer = MappingNormalizer(
            config.load_operators()
        )

        self.category_normalizer = MappingNormalizer(
            config.load_categories()
        )

        rules = config.load_rules()

        self.missing_detector = MissingValueDetector(
            rules.get("missing_values", [])
        )

    def normalize_operator(self, value: str | None) -> str | None:
        if self.missing_detector.is_missing(value):
            return None

        normalized = TextNormalizer.normalize(value)

        return self.operator_normalizer.normalize(normalized)

    def normalize_category(self, value: str | None) -> str | None:
        if self.missing_detector.is_missing(value):
            return None

        normalized = TextNormalizer.normalize(value)

        return self.category_normalizer.normalize(normalized)

    def normalize_name(self, value: str | None) -> str | None:
        return TextNormalizer.normalize_name(value)

    def normalize_voltage(
        self,
        value: object,
    ) -> UnitNormalizationResult:
        if self.missing_detector.is_missing(value):
            return UnitNormalizationResult(
                original_value=value,
                normalized_value=None,
                original_unit=None,
                normalized_unit="kV",
                transformed=False,
                valid=True,
                reason="Missing value",
            )

        return UnitNormalizer.normalize_voltage(value)

    def normalize_capacity(
        self,
        value: object,
    ) -> UnitNormalizationResult:
        if self.missing_detector.is_missing(value):
            return UnitNormalizationResult(
                original_value=value,
                normalized_value=None,
                original_unit=None,
                normalized_unit="MW",
                transformed=False,
                valid=True,
                reason="Missing value",
            )

        return UnitNormalizer.normalize_capacity(value)

    def is_missing(self, value: object) -> bool:
        return self.missing_detector.is_missing(value)