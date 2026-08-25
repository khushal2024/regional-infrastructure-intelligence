from __future__ import annotations

from typing import Any

from app.models.records import ValidationIssue


class RecordValidator:
    """
    Validates normalized infrastructure records.

    Validation is deliberately conservative:
    it detects problems but does not invent replacement values.
    """

    REQUIRED_FIELDS = {
        "record_id",
        "name",
        "category",
    }

    def validate_required_fields(
        self,
        record: dict[str, Any],
    ) -> list[ValidationIssue]:
        issues: list[ValidationIssue] = []

        for field in self.REQUIRED_FIELDS:
            value = record.get(field)

            if value is None:
                issues.append(
                    ValidationIssue(
                        field=field,
                        code="MISSING_REQUIRED_FIELD",
                        message=f"Required field '{field}' is missing",
                        severity="error",
                        value=value,
                    )
                )

            elif isinstance(value, str) and not value.strip():
                issues.append(
                    ValidationIssue(
                        field=field,
                        code="EMPTY_REQUIRED_FIELD",
                        message=f"Required field '{field}' is empty",
                        severity="error",
                        value=value,
                    )
                )

        return issues

    def validate_category(
        self,
        category: Any,
    ) -> list[ValidationIssue]:
        if category is None:
            return [
                ValidationIssue(
                    field="category",
                    code="UNKNOWN_CATEGORY",
                    message="Infrastructure category is unknown",
                    severity="warning",
                    value=category,
                )
            ]

        if not isinstance(category, str):
            return [
                ValidationIssue(
                    field="category",
                    code="INVALID_CATEGORY_TYPE",
                    message="Infrastructure category must be text",
                    severity="error",
                    value=category,
                )
            ]

        return []

    def validate_unit_result(
        self,
        field: str,
        result: Any,
    ) -> list[ValidationIssue]:
        issues: list[ValidationIssue] = []

        if not result.valid:
            issues.append(
                ValidationIssue(
                    field=field,
                    code="INVALID_UNIT_VALUE",
                    message=result.reason or "Invalid unit value",
                    severity="error",
                    value=result.original_value,
                )
            )

        return issues

    def validate_voltage(
        self,
        result: Any,
    ) -> list[ValidationIssue]:
        return self.validate_unit_result(
            "voltage",
            result,
        )

    def validate_capacity(
        self,
        result: Any,
    ) -> list[ValidationIssue]:
        return self.validate_unit_result(
            "capacity",
            result,
        )

    def validate(
        self,
        record: dict[str, Any],
        voltage_result: Any = None,
        capacity_result: Any = None,
    ) -> list[ValidationIssue]:
        """
        Validate a normalized record and return all issues.
        """

        issues: list[ValidationIssue] = []

        issues.extend(
            self.validate_required_fields(record)
        )

        issues.extend(
            self.validate_category(
                record.get("category")
            )
        )

        if voltage_result is not None:
            issues.extend(
                self.validate_voltage(voltage_result)
            )

        if capacity_result is not None:
            issues.extend(
                self.validate_capacity(capacity_result)
            )

        return issues