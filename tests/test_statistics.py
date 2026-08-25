from app.processing.processor import RecordProcessor
from app.statistics import StatisticsCollector


def test_statistics_for_valid_record():
    processor = RecordProcessor()

    source = {
        "record_id": "STAT-001",
        "name": "  Peshawar    Substation ",
        "operator": " wapda ",
        "category": "sub-station",
        "voltage": "132000 V",
        "capacity": "50000 kW",
    }

    result = processor.process(source)

    statistics = StatisticsCollector().collect(
        [result]
    )

    assert statistics.total_records == 1
    assert statistics.successful_records == 1
    assert statistics.records_requiring_review == 0

    assert statistics.total_transformations >= 5

    assert statistics.total_validation_issues == 0


def test_statistics_detect_review_record():
    processor = RecordProcessor()

    source = {
        "record_id": "STAT-002",
        "name": "Bad Substation",
        "operator": "WAPDA",
        "category": "substation",
        "voltage": "abc",
        "capacity": "50 MW",
    }

    result = processor.process(source)

    statistics = StatisticsCollector().collect(
        [result]
    )

    assert statistics.total_records == 1
    assert statistics.records_requiring_review == 1
    assert statistics.total_validation_issues >= 1


def test_statistics_field_counts():
    processor = RecordProcessor()

    source = {
        "record_id": "STAT-003",
        "name": "  Peshawar Substation ",
        "operator": " wapda ",
        "category": "sub-station",
        "voltage": "132000 V",
        "capacity": "50000 kW",
    }

    result = processor.process(source)

    statistics = StatisticsCollector().collect(
        [result]
    )

    assert "name" in statistics.field_statistics
    assert "operator" in statistics.field_statistics
    assert "category" in statistics.field_statistics
    assert "voltage" in statistics.field_statistics
    assert "capacity" in statistics.field_statistics


def test_statistics_empty_input():
    statistics = StatisticsCollector().collect([])

    assert statistics.total_records == 0
    assert statistics.successful_records == 0
    assert statistics.records_requiring_review == 0
    assert statistics.total_transformations == 0
    assert statistics.total_validation_issues == 0

    assert statistics.success_rate == 0.0
    assert statistics.review_rate == 0.0