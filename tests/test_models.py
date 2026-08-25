from app.models.records import (
    InfrastructureRecord,
    NormalizedRecord,
    ProcessingStatistics,
)


def test_infrastructure_record():
    record = InfrastructureRecord(
        record_id="INF-001",
        source={
            "name": "Peshawar Substation",
            "voltage": "132 kV",
        },
    )

    assert record.record_id == "INF-001"
    assert record.source["voltage"] == "132 kV"


def test_normalized_record_defaults():
    record = NormalizedRecord(
        record_id="INF-001",
        source={"name": "Peshawar Substation"},
    )

    assert record.review_required is False
    assert record.review_reasons == []
    assert record.audit == []


def test_processing_statistics_defaults():
    statistics = ProcessingStatistics()

    assert statistics.total_records == 0
    assert statistics.successful_records == 0
    assert statistics.review_records == 0