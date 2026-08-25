from __future__ import annotations

from app.models.records import NormalizedRecord
from app.statistics.models import (
    FieldStatistics,
    ProcessingStatistics,
)


class StatisticsCollector:
    """
    Calculates processing and data-quality statistics
    from normalized records and their audit trails.
    """

    def collect(
        self,
        results: list[NormalizedRecord],
    ) -> ProcessingStatistics:

        statistics = ProcessingStatistics(
            total_records=len(results)
        )

        for result in results:

            if result.review_required:
                statistics.records_requiring_review += 1
            else:
                statistics.successful_records += 1

            for entry in result.audit:

                # -------------------------------------------------
                # VALIDATION EVENTS
                # -------------------------------------------------

                if entry.operation == "validation":
                    if not entry.success:
                        statistics.total_validation_issues += 1

                    continue

                # -------------------------------------------------
                # TRANSFORMATION EVENTS
                # -------------------------------------------------

                field_stats = (
                    statistics.field_statistics.setdefault(
                        entry.field,
                        FieldStatistics(),
                    )
                )

                field_stats.processed += 1

                if entry.changed:
                    field_stats.changed += 1
                    statistics.total_transformations += 1

                if not entry.success:
                    field_stats.failed += 1

        return statistics