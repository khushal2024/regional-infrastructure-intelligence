from app.normalizers.units import UnitNormalizer
from app.validation.service import ValidationService


def test_valid_record_does_not_require_review():
    service = ValidationService()

    record = {
        "record_id": "INF-001",
        "name": "Peshawar Substation",
        "category": "substation",
    }

    voltage = UnitNormalizer.normalize_voltage("132 kV")
    capacity = UnitNormalizer.normalize_capacity("50 MW")

    issues, review_required, reasons = service.validate(
        record,
        voltage,
        capacity,
    )

    assert issues == []
    assert review_required is False
    assert reasons == []


def test_invalid_voltage_requires_review():
    service = ValidationService()

    record = {
        "record_id": "INF-002",
        "name": "Peshawar Substation",
        "category": "substation",
    }

    voltage = UnitNormalizer.normalize_voltage("abc")
    capacity = UnitNormalizer.normalize_capacity("50 MW")

    issues, review_required, reasons = service.validate(
        record,
        voltage,
        capacity,
    )

    assert review_required is True
    assert len(issues) == 1
    assert "Invalid voltage format" in reasons[0]