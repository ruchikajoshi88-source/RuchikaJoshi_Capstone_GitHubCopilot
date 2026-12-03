from decimal import Decimal

import pytest

from apps.unit_converter.conversions import convert_value


@pytest.mark.parametrize(
    ("raw_value", "operation", "expected"),
    [
        ("0", "C_TO_F", "32.00"),
        ("100", "C_TO_F", "212.00"),
        ("-40", "C_TO_F", "-40.00"),
        ("32", "F_TO_C", "0.00"),
        ("212", "F_TO_C", "100.00"),
        ("-40", "F_TO_C", "-40.00"),
        ("10", "KM_TO_MI", "6.21"),
        ("1.25", "KM_TO_MI", "0.78"),
        ("10", "KG_TO_LB", "22.05"),
        ("1.25", "KG_TO_LB", "2.76"),
    ],
)
def test_convert_value_returns_rounded_result(raw_value, operation, expected):
    assert convert_value(raw_value, operation) == Decimal(expected)


@pytest.mark.parametrize(
    ("raw_value", "expected"),
    [
        ("32.009", Decimal("0.01")),
        ("31.991", Decimal("-0.01")),
    ],
)
def test_fahrenheit_to_celsius_uses_half_up_rounding(raw_value, expected):
    assert convert_value(raw_value, "F_TO_C") == expected


@pytest.mark.parametrize("raw_value", ["31.996", "32.004"])
def test_fahrenheit_to_celsius_normalizes_rounded_zero(raw_value):
    result = convert_value(raw_value, "F_TO_C")

    assert result == Decimal("0.00")
    assert not result.is_signed()


@pytest.mark.parametrize(
    "raw_value",
    ["", " ", "abc", "NaN", "Infinity", "1_0", "1e1000"],
)
def test_convert_value_rejects_invalid_numeric_input(raw_value):
    with pytest.raises(ValueError):
        convert_value(raw_value, "C_TO_F")


def test_convert_value_rejects_unsupported_operation():
    with pytest.raises(ValueError, match="supported conversion"):
        convert_value("10", "YARDS_TO_METERS")
