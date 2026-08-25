from app.processing.processor import RecordProcessor


def test_process_valid_record():
    processor = RecordProcessor()

    source = {
        "record_id": "INF-001",
        "name": "  Peshawar    Substation ",
        "operator": " wapda ",
        "category": "sub-station",
        "voltage": "132000 V",
        "capacity": "50000 kW",
    }

    result = processor.process(source)

    assert result.record_id == "INF-001"

    assert result.normalized["name"] == "Peshawar Substation"
    assert result.normalized["operator"] == "WAPDA"
    assert result.normalized["category"] == "substation"

    assert result.normalized["voltage"] == 132
    assert result.normalized["voltage_unit"] == "kV"

    assert result.normalized["capacity"] == 50
    assert result.normalized["capacity_unit"] == "MW"

    assert result.review_required is False
    assert result.review_reasons == []

def test_source_values_are_preserved():
    processor = RecordProcessor()

    source = {
        "record_id": "INF-002",
        "name": "  Peshawar    Substation ",
        "operator": " wapda ",
        "category": "sub-station",
        "voltage": "132000 V",
        "capacity": "50000 kW",
    }

    result = processor.process(source)

    assert (
        result.source["name"]
        == "  Peshawar    Substation "
    )

    assert result.source["operator"] == " wapda "

    assert result.source["voltage"] == "132000 V"

    assert result.source["capacity"] == "50000 kW"

def test_audit_trail_contains_transformations():
    processor = RecordProcessor()

    source = {
        "record_id": "INF-003",
        "name": "  Peshawar    Substation ",
        "operator": " wapda ",
        "category": "sub-station",
        "voltage": "132000 V",
        "capacity": "50000 kW",
    }

    result = processor.process(source)

    assert len(result.audit) >= 5

    fields = {
    entry.field
    for entry in result.audit
}

    assert "name" in fields
    assert "operator" in fields
    assert "category" in fields
    assert "voltage" in fields
    assert "capacity" in fields

def test_voltage_audit_contains_conversion():
    processor = RecordProcessor()

    source = {
        "record_id": "INF-004",
        "name": "Peshawar Substation",
        "operator": "WAPDA",
        "category": "substation",
        "voltage": "132000 V",
        "capacity": "50 MW",
    }

    result = processor.process(source)

    voltage_audit = next(
    entry
    for entry in result.audit
    if entry.field == "voltage"
)

    assert voltage_audit.original_value == "132000 V"
    assert voltage_audit.normalized_value == 132
    assert voltage_audit.operation == "unit_conversion"
    assert voltage_audit.changed is True
    assert voltage_audit.success is True

def test_invalid_record_requires_review():
    processor = RecordProcessor()

    source = {
        "record_id": "INF-005",
        "name": "Bad Substation",
        "operator": "WAPDA",
        "category": "substation",
        "voltage": "abc",
        "capacity": "50 MW",
    }

    result = processor.process(source)

    assert result.review_required is True

    assert any(
        "Invalid voltage" in reason
        for reason in result.review_reasons
    )

def test_unknown_information_is_not_invented():
    processor = RecordProcessor()

    source = {
        "record_id": "INF-006",
        "name": "Unknown Facility",
        "operator": "Unknown Energy Company",
        "category": "substation",
        "voltage": "unknown",
        "capacity": "unknown",
    }

    result = processor.process(source)

    assert (
        result.normalized["operator"]
        == "Unknown Energy Company"
    )

    assert result.normalized["voltage"] is None
    assert result.normalized["capacity"] is None

def test_processing_does_not_modify_input():
    processor = RecordProcessor()

    source = {
        "record_id": "INF-007",
        "name": "  Peshawar   Substation ",
        "operator": " wapda ",
        "category": "sub-station",
        "voltage": "132000 V",
        "capacity": "50000 kW",
    }

    original_source = dict(source)

    processor.process(source)

    assert source == original_source