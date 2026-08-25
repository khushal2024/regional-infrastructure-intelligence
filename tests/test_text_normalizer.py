import pytest

from app.normalizers.text import TextNormalizer


def test_none_remains_none():
    assert TextNormalizer.normalize(None) is None


def test_empty_string_becomes_none():
    assert TextNormalizer.normalize("") is None


def test_whitespace_only_becomes_none():
    assert TextNormalizer.normalize("     ") is None


def test_leading_and_trailing_whitespace_is_removed():
    result = TextNormalizer.normalize("   Peshawar Substation   ")

    assert result == "Peshawar Substation"


def test_multiple_spaces_are_collapsed():
    result = TextNormalizer.normalize(
        "Peshawar     132KV       Substation"
    )

    assert result == "Peshawar 132KV Substation"


def test_newlines_and_tabs_are_normalized():
    result = TextNormalizer.normalize(
        "Peshawar\n132KV\tSubstation"
    )

    assert result == "Peshawar 132KV Substation"


def test_unicode_normalization():
    value = "Peshawar\u00a0Substation"

    result = TextNormalizer.normalize(value)

    assert result == "Peshawar Substation"


def test_non_string_value_raises_type_error():
    with pytest.raises(TypeError):
        TextNormalizer.normalize(132)

def test_name_normalization():
    result = TextNormalizer.normalize_name(
        "   Peshawar    Substation   "
    )

    assert result == "Peshawar Substation"


def test_name_comma_spacing():
    result = TextNormalizer.normalize_name(
        "Peshawar, Khyber Pakhtunkhwa"
    )

    assert result == "Peshawar, Khyber Pakhtunkhwa"


def test_name_hyphen_spacing():
    result = TextNormalizer.normalize_name(
        "Peshawar - North"
    )

    assert result == "Peshawar - North"


def test_name_slash_spacing():
    result = TextNormalizer.normalize_name(
        "North/West Facility"
    )

    assert result == "North / West Facility"


def test_name_missing_value():
    assert TextNormalizer.normalize_name("   ") is None