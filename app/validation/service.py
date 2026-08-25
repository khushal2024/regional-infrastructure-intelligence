from __future__ import annotations

from typing import Any

from app.models.records import ValidationIssue
from app.review.detector import ReviewDetector
from app.validation.record_validator import RecordValidator


class ValidationService:
    """
    Coordinates validation and manual-review detection.
    """

    def __init__(self) -> None:
        self.validator = RecordValidator()
        self.review_detector = ReviewDetector()

    def validate(
        self,
        record: dict[str, Any],
        voltage_result: Any = None,
        capacity_result: Any = None,
    ) -> tuple[list[ValidationIssue], bool, list[str]]:
        issues = self.validator.validate(
            record=record,
            voltage_result=voltage_result,
            capacity_result=capacity_result,
        )

        review_required = self.review_detector.requires_review(
            issues
        )

        review_reasons = self.review_detector.reasons(
            issues
        )

        return (
            issues,
            review_required,
            review_reasons,
        )