from app.config import ConfigLoader


def test_configuration_files_load():
    config = ConfigLoader()

    operators = config.load_operators()
    categories = config.load_categories()
    rules = config.load_rules()

    assert operators
    assert categories
    assert rules


def test_operator_mapping_exists():
    config = ConfigLoader()

    operators = config.load_operators()

    assert operators["wapda"] == "WAPDA"


def test_category_mapping_exists():
    config = ConfigLoader()

    categories = config.load_categories()

    assert categories["sub-station"] == "substation"