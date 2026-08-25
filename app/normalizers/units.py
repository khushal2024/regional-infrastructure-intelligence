from __future__ import annotations

import re

from app.models.records import UnitNormalizationResult


class UnitNormalizer:
    """
    Normalizes voltage and capacity values into consistent units.

    Supported voltage units:
        V
        kV
        MV

    Supported capacity units:
        W
        kW
        MW
        GW
    """

    VOLTAGE_FACTORS_TO_KV = {
        "v": 0.001,
        "kv": 1.0,
        "mv": 1000.0,
    }

    CAPACITY_FACTORS_TO_MW = {
        "w": 0.000001,
        "kw": 0.001,
        "mw": 1.0,
        "gw": 1000.0,
    }

    VOLTAGE_PATTERN = re.compile(
        r"^\s*([+-]?(?:\d+(?:\.\d*)?|\.\d+))\s*([a-zA-Z]+)\s*$"
    )

    CAPACITY_PATTERN = re.compile(
        r"^\s*([+-]?(?:\d+(?:\.\d*)?|\.\d+))\s*([a-zA-Z]+)\s*$"
    )

    @classmethod
    def normalize_voltage(
        cls,
        value: object,
    ) -> UnitNormalizationResult:
        """
        Convert a voltage value to kV.
        """

        if value is None:
            return UnitNormalizationResult(
                original_value=value,
                normalized_value=None,
                original_unit=None,
                normalized_unit="kV",
                transformed=False,
                valid=True,
                reason="Missing value",
            )

        parsed = cls._parse(value, cls.VOLTAGE_PATTERN)

        if parsed is None:
            return UnitNormalizationResult(
                original_value=value,
                normalized_value=None,
                original_unit=None,
                normalized_unit="kV",
                transformed=False,
                valid=False,
                reason="Invalid voltage format",
            )

        number, unit = parsed

        unit = unit.lower()

        if unit not in cls.VOLTAGE_FACTORS_TO_KV:
            return UnitNormalizationResult(
                original_value=value,
                normalized_value=None,
                original_unit=unit,
                normalized_unit="kV",
                transformed=False,
                valid=False,
                reason=f"Unsupported voltage unit: {unit}",
            )

        if number < 0:
            return UnitNormalizationResult(
                original_value=value,
                normalized_value=None,
                original_unit=unit,
                normalized_unit="kV",
                transformed=False,
                valid=False,
                reason="Voltage cannot be negative",
            )

        normalized = number * cls.VOLTAGE_FACTORS_TO_KV[unit]

        return UnitNormalizationResult(
            original_value=value,
            normalized_value=normalized,
            original_unit=unit,
            normalized_unit="kV",
            transformed=unit != "kv",
            valid=True,
        )

    @classmethod
    def normalize_capacity(
        cls,
        value: object,
    ) -> UnitNormalizationResult:
        """
        Convert a capacity value to MW.
        """

        if value is None:
            return UnitNormalizationResult(
                original_value=value,
                normalized_value=None,
                original_unit=None,
                normalized_unit="MW",
                transformed=False,
                valid=True,
                reason="Missing value",
            )

        parsed = cls._parse(value, cls.CAPACITY_PATTERN)

        if parsed is None:
            return UnitNormalizationResult(
                original_value=value,
                normalized_value=None,
                original_unit=None,
                normalized_unit="MW",
                transformed=False,
                valid=False,
                reason="Invalid capacity format",
            )

        number, unit = parsed

        unit = unit.lower()

        if unit not in cls.CAPACITY_FACTORS_TO_MW:
            return UnitNormalizationResult(
                original_value=value,
                normalized_value=None,
                original_unit=unit,
                normalized_unit="MW",
                transformed=False,
                valid=False,
                reason=f"Unsupported capacity unit: {unit}",
            )

        if number < 0:
            return UnitNormalizationResult(
                original_value=value,
                normalized_value=None,
                original_unit=unit,
                normalized_unit="MW",
                transformed=False,
                valid=False,
                reason="Capacity cannot be negative",
            )

        normalized = number * cls.CAPACITY_FACTORS_TO_MW[unit]

        return UnitNormalizationResult(
            original_value=value,
            normalized_value=normalized,
            original_unit=unit,
            normalized_unit="MW",
            transformed=unit != "mw",
            valid=True,
        )

    @staticmethod
    def _parse(
        value: object,
        pattern: re.Pattern[str],
    ) -> tuple[float, str] | None:
        """
        Parse a numeric value followed by a unit.
        """

        if isinstance(value, (int, float)):
            return None

        if not isinstance(value, str):
            return None

        match = pattern.match(value)

        if not match:
            return None

        number = float(match.group(1))
        unit = match.group(2)

        return number, unit