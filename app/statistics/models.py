from __future__ import annotations

from pydantic import BaseModel, Field


class FieldStatistics(BaseModel):
    """
    Statistics for a single processed field.
    """

    processed: int = 0
    changed: int = 0
    failed: int = 0

    @property
    def change_rate(self) -> float:
        if self.processed == 0:
            return 0.0

        return self.changed / self.processed


class ProcessingStatistics(BaseModel):
    """
    Overall processing and data-quality statistics.
    """

    total_records: int = 0
    successful_records: int = 0
    records_requiring_review: int = 0

    total_transformations: int = 0
    total_validation_issues: int = 0

    field_statistics: dict[str, FieldStatistics] = Field(
        default_factory=dict
    )

    @property
    def review_rate(self) -> float:
        if self.total_records == 0:
            return 0.0

        return (
            self.records_requiring_review
            / self.total_records
        )

    @property
    def success_rate(self) -> float:
        if self.total_records == 0:
            return 0.0

        return (
            self.successful_records
            / self.total_records
        )