from app.normalizers.service import NormalizationService


def test_operator_normalization():
    service = NormalizationService()

    assert service.normalize_operator("WAPDA") == "WAPDA"
    assert service.normalize_operator("wapda") == "WAPDA"
    assert service.normalize_operator("  WaPdA  ") == "WAPDA"


def test_category_normalization():
    service = NormalizationService()

    assert service.normalize_category("sub-station") == "substation"
    assert service.normalize_category("Sub Station") == "substation"
    assert service.normalize_category("SOLAR FARM") == "solar"


def test_missing_operator():
    service = NormalizationService()

    assert service.normalize_operator("N/A") is None
    assert service.normalize_operator("unknown") is None


def test_unknown_operator_is_not_invented():
    service = NormalizationService()

    result = service.normalize_operator("Completely Unknown Energy")

    assert result == "Completely Unknown Energy"

def test_name_normalization():
    service = NormalizationService()

    result = service.normalize_name(
        "   Peshawar     132KV    Substation   "
    )

    assert result == "Peshawar 132KV Substation"


def test_operator_with_messy_whitespace():
    service = NormalizationService()

    result = service.normalize_operator(
        "   WaPdA   "
    )

    assert result == "WAPDA"


def test_category_with_messy_whitespace():
    service = NormalizationService()

    result = service.normalize_category(
        "   Sub   Station   "
    )

    # Important:
    # "Sub Station" after whitespace cleanup becomes
    # "Sub Station", which is configured as "substation".
    assert result == "substation"

def test_service_voltage_normalization():
    service = NormalizationService()

    result = service.normalize_voltage("132000 V")

    assert result.valid
    assert result.normalized_value == 132
    assert result.normalized_unit == "kV"


def test_service_capacity_normalization():
    service = NormalizationService()

    result = service.normalize_capacity("50000 kW")

    assert result.valid
    assert result.normalized_value == 50
    assert result.normalized_unit == "MW"


def test_service_missing_voltage():
    service = NormalizationService()

    result = service.normalize_voltage("N/A")

    assert result.valid
    assert result.normalized_value is None


def test_service_invalid_voltage():
    service = NormalizationService()

    result = service.normalize_voltage("abc")

    assert not result.valid