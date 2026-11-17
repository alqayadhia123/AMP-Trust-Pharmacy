from src.preprocessing.mic import parse_mic_value


def test_exact_mic():
    result = parse_mic_value("4")
    assert result.operator == "="
    assert result.numeric_value == 4.0


def test_censored_mic_preserves_operator():
    result = parse_mic_value(">32")
    assert result.operator == ">"
    assert result.numeric_value == 32.0


def test_invalid_or_nonpositive_mic_is_not_numeric():
    assert parse_mic_value("not reported").numeric_value is None
    assert parse_mic_value("0").numeric_value is None
    assert parse_mic_value("-2").numeric_value is None
