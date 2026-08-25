from app.normalizers.missing import MissingValueDetector


def test_missing_values():
    detector = MissingValueDetector(
        [
            "",
            "n/a",
            "unknown",
            "-"
        ]
    )

    assert detector.is_missing(None)
    assert detector.is_missing("")
    assert detector.is_missing("N/A")
    assert detector.is_missing(" unknown ")
    assert detector.is_missing("-")


def test_real_value_is_not_missing():
    detector = MissingValueDetector(
        [
            "",
            "n/a",
            "unknown"
        ]
    )

    assert not detector.is_missing("WAPDA")
    assert not detector.is_missing("132 kV")