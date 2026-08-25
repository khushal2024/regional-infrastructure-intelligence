from __future__ import annotations

import logging
from typing import Any

from app.audit.builder import AuditBuilder
from app.models import NormalizedRecord
from app.normalizers.service import NormalizationService
from app.validation.service import ValidationService


class RecordProcessor:
    """
    Processes a single infrastructure record.

    Responsibilities:
    - text normalization
    - operator mapping
    - category mapping
    - voltage normalization
    - capacity normalization
    - validation
    - audit trail creation
    - structured logging

    Statistics collection is intentionally NOT handled here.
    StatisticsCollector operates on a list of NormalizedRecord objects
    at the pipeline level.
    """

    def __init__(
        self,
        normalizer: NormalizationService | None = None,
        validator: ValidationService | None = None,
        logger: logging.Logger | None = None,
    ) -> None:
        self.normalizer = normalizer or NormalizationService()
        self.validator = validator or ValidationService()
        self.logger = logger or logging.getLogger(
            "app.processing.processor"
        )

    def process(
        self,
        source_record: dict[str, Any],
    ) -> NormalizedRecord:
        """
        Process a single infrastructure record.

        The original source record is never modified.
        """

        source = dict(source_record)

        record_id = source.get("record_id")

        audit = AuditBuilder()

        self.logger.info(
            "Processing record",
            extra={
                "event": "record_processing_started",
                "record_id": record_id,
            },
        )

        # ---------------------------------------------------------
        # NAME
        # ---------------------------------------------------------

        original_name = source.get("name")

        normalized_name = self.normalizer.normalize_name(
            original_name
        )

        audit.add(
            field="name",
            operation="text_normalization",
            original_value=original_name,
            normalized_value=normalized_name,
            rule="TextNormalizer.normalize_name",
            changed=original_name != normalized_name,
        )

        # ---------------------------------------------------------
        # OPERATOR
        # ---------------------------------------------------------

        original_operator = source.get("operator")

        normalized_operator = self.normalizer.normalize_operator(
            original_operator
        )

        audit.add(
            field="operator",
            operation="mapping",
            original_value=original_operator,
            normalized_value=normalized_operator,
            rule="config/operators.json",
            changed=original_operator != normalized_operator,
        )

        # ---------------------------------------------------------
        # CATEGORY
        # ---------------------------------------------------------

        # Support both input formats:
        #
        # 1. "category": "sub-station"
        # 2. "type": "sub-station"
        #
        # Prefer "category" when it exists.
        original_category = source.get("category")

        if original_category is None:
            original_category = source.get("type")

        normalized_category = self.normalizer.normalize_category(
            original_category
        )

        audit.add(
            field="category",
            operation="mapping",
            original_value=original_category,
            normalized_value=normalized_category,
            rule="config/categories.json",
            changed=original_category != normalized_category,
        )

        # ---------------------------------------------------------
        # VOLTAGE
        # ---------------------------------------------------------

        original_voltage = source.get("voltage")

        voltage_result = self.normalizer.normalize_voltage(
            original_voltage
        )

        audit.add(
            field="voltage",
            operation="unit_conversion",
            original_value=original_voltage,
            normalized_value=voltage_result.normalized_value,
            rule="Voltage → kV",
            changed=voltage_result.transformed,
            success=voltage_result.valid,
            message=voltage_result.reason,
        )

        # ---------------------------------------------------------
        # CAPACITY
        # ---------------------------------------------------------

        original_capacity = source.get("capacity")

        capacity_result = self.normalizer.normalize_capacity(
            original_capacity
        )

        audit.add(
            field="capacity",
            operation="unit_conversion",
            original_value=original_capacity,
            normalized_value=capacity_result.normalized_value,
            rule="Capacity → MW",
            changed=capacity_result.transformed,
            success=capacity_result.valid,
            message=capacity_result.reason,
        )

        # ---------------------------------------------------------
        # BUILD NORMALIZED DATA
        # ---------------------------------------------------------

        normalized = {
            "name": normalized_name,
            "operator": normalized_operator,
            "category": normalized_category,
            "voltage": voltage_result.normalized_value,
            "voltage_unit": voltage_result.normalized_unit,
            "capacity": capacity_result.normalized_value,
            "capacity_unit": capacity_result.normalized_unit,
        }

        # ---------------------------------------------------------
        # VALIDATION
        # ---------------------------------------------------------

        issues, review_required, review_reasons = (
            self.validator.validate(
                record={
                    "record_id": record_id,
                    **normalized,
                },
                voltage_result=voltage_result,
                capacity_result=capacity_result,
            )
        )

        # ---------------------------------------------------------
        # LOG REVIEW REQUIREMENT
        # ---------------------------------------------------------

        if review_required:
            self.logger.warning(
                "Record requires review",
                extra={
                    "event": "record_review_required",
                    "record_id": record_id,
                    "issue_count": len(issues),
                    "review_reasons": review_reasons,
                },
            )

        # ---------------------------------------------------------
        # ADD VALIDATION ISSUES TO AUDIT
        # ---------------------------------------------------------

        for issue in issues:
            audit.add(
                field=issue.field,
                operation="validation",
                original_value=issue.value,
                normalized_value=None,
                rule=issue.code,
                changed=False,
                success=False,
                message=issue.message,
            )

        # ---------------------------------------------------------
        # BUILD FINAL RESULT
        # ---------------------------------------------------------

        result = NormalizedRecord(
            record_id=record_id,
            source=source,
            normalized=normalized,
            review_required=review_required,
            review_reasons=review_reasons,
            audit=audit.build(),
        )

        self.logger.info(
            "Record processed successfully",
            extra={
                "event": "record_processing_completed",
                "record_id": record_id,
                "review_required": review_required,
            },
        )

        return result