from app.normalizers.units import UnitNormalizer


def test_voltage_kv():
    result = UnitNormalizer.normalize_voltage("132 kV")

    assert result.valid
    assert result.normalized_value == 132
    assert result.normalized_unit == "kV"


def test_voltage_uppercase_kv():
    result = UnitNormalizer.normalize_voltage("132KV")

    assert result.valid
    assert result.normalized_value == 132


def test_voltage_v_to_kv():
    result = UnitNormalizer.normalize_voltage("132000 V")

    assert result.valid
    assert result.normalized_value == 132


def test_voltage_mv_to_kv():
    result = UnitNormalizer.normalize_voltage("0.132 MV")

    assert result.valid
    assert result.normalized_value == 132


def test_voltage_decimal():
    result = UnitNormalizer.normalize_voltage("33.5 kV")

    assert result.valid
    assert result.normalized_value == 33.5


def test_voltage_missing():
    result = UnitNormalizer.normalize_voltage(None)

    assert result.valid
    assert result.normalized_value is None


def test_voltage_invalid():
    result = UnitNormalizer.normalize_voltage("abc")

    assert not result.valid
    assert result.normalized_value is None


def test_voltage_unsupported_unit():
    result = UnitNormalizer.normalize_voltage("132 GW")

    assert not result.valid


def test_voltage_negative():
    result = UnitNormalizer.normalize_voltage("-132 kV")

    assert not result.valid


def test_voltage_without_unit_is_invalid():
    result = UnitNormalizer.normalize_voltage("132")

    assert not result.valid

def test_capacity_mw():
    result = UnitNormalizer.normalize_capacity("50 MW")

    assert result.valid
    assert result.normalized_value == 50
    assert result.normalized_unit == "MW"


def test_capacity_kw_to_mw():
    result = UnitNormalizer.normalize_capacity("50000 kW")

    assert result.valid
    assert result.normalized_value == 50


def test_capacity_gw_to_mw():
    result = UnitNormalizer.normalize_capacity("0.05 GW")

    assert result.valid
    assert result.normalized_value == 50


def test_capacity_w_to_mw():
    result = UnitNormalizer.normalize_capacity("50000000 W")

    assert result.valid
    assert result.normalized_value == 50


def test_capacity_decimal():
    result = UnitNormalizer.normalize_capacity("12.5 MW")

    assert result.valid
    assert result.normalized_value == 12.5


def test_capacity_missing():
    result = UnitNormalizer.normalize_capacity(None)

    assert result.valid
    assert result.normalized_value is None


def test_capacity_invalid():
    result = UnitNormalizer.normalize_capacity("abc")

    assert not result.valid


def test_capacity_unsupported_unit():
    result = UnitNormalizer.normalize_capacity("50 kV")

    assert not result.valid


def test_capacity_negative():
    result = UnitNormalizer.normalize_capacity("-50 MW")

    assert not result.valid


def test_capacity_without_unit_is_invalid():
    result = UnitNormalizer.normalize_capacity("50")

    assert not result.valid