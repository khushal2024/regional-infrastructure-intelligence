from app.normalizers.mapping import MappingNormalizer


def test_mapping_is_case_insensitive():
    normalizer = MappingNormalizer(
        {
            "wapda": "WAPDA",
        }
    )

    assert normalizer.normalize("WAPDA") == "WAPDA"
    assert normalizer.normalize("WaPdA") == "WAPDA"


def test_mapping_handles_whitespace():
    normalizer = MappingNormalizer(
        {
            "wapda": "WAPDA",
        }
    )

    assert normalizer.normalize("  wapda  ") == "WAPDA"


def test_unknown_value_is_preserved():
    normalizer = MappingNormalizer(
        {
            "wapda": "WAPDA",
        }
    )

    assert normalizer.normalize("Unknown Operator") == "Unknown Operator"


def test_empty_value_returns_none():
    normalizer = MappingNormalizer(
        {
            "wapda": "WAPDA",
        }
    )

    assert normalizer.normalize("") is None