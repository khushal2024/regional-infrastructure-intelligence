from app.models.records import ValidationIssue
from app.validation.record_validator import RecordValidator


def test_missing_required_field():
    validator = RecordValidator()

    record = {
        "record_id": "INF-001",
        "name": "Peshawar Substation",
    }

    issues = validator.validate_required_fields(record)

    assert any(
        issue.field == "category"
        for issue in issues
    )


def test_all_required_fields_present():
    validator = RecordValidator()

    record = {
        "record_id": "INF-001",
        "name": "Peshawar Substation",
        "category": "substation",
    }

    issues = validator.validate_required_fields(record)

    assert issues == []

def test_empty_required_name():
    validator = RecordValidator()

    record = {
        "record_id": "INF-001",
        "name": "   ",
        "category": "substation",
    }

    issues = validator.validate_required_fields(record)

    assert any(
        issue.code == "EMPTY_REQUIRED_FIELD"
        and issue.field == "name"
        for issue in issues
    )
def test_missing_category():
    validator = RecordValidator()

    issues = validator.validate_category(None)

    assert len(issues) == 1
    assert issues[0].code == "UNKNOWN_CATEGORY"
    assert issues[0].severity == "warning"


def test_valid_category():
    validator = RecordValidator()

    issues = validator.validate_category("substation")

    assert issues == []


def test_invalid_category_type():
    validator = RecordValidator()

    issues = validator.validate_category(123)

    assert len(issues) == 1
    assert issues[0].code == "INVALID_CATEGORY_TYPE"

from app.normalizers.units import UnitNormalizer


def test_invalid_voltage_creates_issue():
    validator = RecordValidator()

    result = UnitNormalizer.normalize_voltage("abc")

    issues = validator.validate_voltage(result)

    assert len(issues) == 1
    assert issues[0].field == "voltage"
    assert issues[0].code == "INVALID_UNIT_VALUE"
def test_valid_voltage_creates_no_issue():
    validator = RecordValidator()

    result = UnitNormalizer.normalize_voltage("132 kV")

    issues = validator.validate_voltage(result)

    assert issues == []

from app.review.detector import ReviewDetector


def test_review_required_for_error():
    detector = ReviewDetector()

    issues = [
        ValidationIssue(
            field="voltage",
            code="INVALID_UNIT_VALUE",
            message="Invalid voltage format",
            severity="error",
        )
    ]

    assert detector.requires_review(issues)


def test_review_required_for_warning():
    detector = ReviewDetector()

    issues = [
        ValidationIssue(
            field="category",
            code="UNKNOWN_CATEGORY",
            message="Infrastructure category is unknown",
            severity="warning",
        )
    ]

    assert detector.requires_review(issues)


def test_no_review_when_no_issues():
    detector = ReviewDetector()

    assert not detector.requires_review([])

def test_review_reasons():
    detector = ReviewDetector()

    issues = [
        ValidationIssue(
            field="voltage",
            code="INVALID_UNIT_VALUE",
            message="Invalid voltage format",
            severity="error",
        ),
        ValidationIssue(
            field="category",
            code="UNKNOWN_CATEGORY",
            message="Infrastructure category is unknown",
            severity="warning",
        ),
    ]

    reasons = detector.reasons(issues)

    assert reasons == [
        "Invalid voltage format",
        "Infrastructure category is unknown",
    ]