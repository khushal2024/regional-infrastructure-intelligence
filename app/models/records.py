from __future__ import annotations

from typing import Any

from pydantic import BaseModel, Field


class AuditEntry(BaseModel):
    """
    Represents one transformation performed on a source value.
    """

    field: str
    operation: str
    original_value: Any = None
    normalized_value: Any = None
    rule: str
    changed: bool = False
    success: bool = True
    message: str | None = None


class ValidationIssue(BaseModel):
    """
    Represents a validation or data-quality issue.
    """

    field: str
    code: str
    message: str
    severity: str = "error"
    value: Any = None


class InfrastructureRecord(BaseModel):
    """
    Represents a source infrastructure record.
    """

    record_id: str
    source: dict[str, Any] = Field(default_factory=dict)


class NormalizedRecord(BaseModel):
    """
    Represents a normalized infrastructure record.
    """

    record_id: str
    source: dict[str, Any] = Field(default_factory=dict)
    normalized: dict[str, Any] = Field(default_factory=dict)
    review_required: bool = False
    review_reasons: list[str] = Field(default_factory=list)
    audit: list[AuditEntry] = Field(default_factory=list)


class ProcessingStatistics(BaseModel):
    """
    Summary statistics for a processing run.
    """

    total_records: int = 0
    successful_records: int = 0
    review_records: int = 0
    failed_records: int = 0
    transformations: int = 0
    missing_values: dict[str, int] = Field(default_factory=dict)
    invalid_values: dict[str, int] = Field(default_factory=dict)


class UnitNormalizationResult(BaseModel):
    """
    Result of normalizing a numeric value with a unit.
    """

    original_value: Any = None
    normalized_value: float | None = None
    original_unit: str | None = None
    normalized_unit: str
    transformed: bool = False
    valid: bool = True
    reason: str | None = None

    