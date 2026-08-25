from __future__ import annotations

from typing import Iterable

from app.models.records import ValidationIssue


class ReviewDetector:
    """
    Determines whether a record requires manual review.
    """

    REVIEW_SEVERITIES = {
        "error",
        "warning",
    }

    def requires_review(
        self,
        issues: Iterable[ValidationIssue],
    ) -> bool:
        return any(
            issue.severity in self.REVIEW_SEVERITIES
            for issue in issues
        )

    def reasons(
        self,
        issues: Iterable[ValidationIssue],
    ) -> list[str]:
        """
        Return human-readable review reasons.
        """

        return [
            issue.message
            for issue in issues
            if issue.severity in self.REVIEW_SEVERITIES
        ]