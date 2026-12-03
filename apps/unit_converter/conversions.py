import re
from decimal import Decimal, DecimalException, ROUND_HALF_UP
from enum import Enum


class ConversionOperation(str, Enum):
    C_TO_F = "C_TO_F"
    F_TO_C = "F_TO_C"
    KM_TO_MI = "KM_TO_MI"
    KG_TO_LB = "KG_TO_LB"


_NUMBER_PATTERN = re.compile(r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?")
_RESULT_QUANTUM = Decimal("0.01")
_MILES_PER_KILOMETER = Decimal("0.621371")
_POUNDS_PER_KILOGRAM = Decimal("2.20462")


def convert_value(raw_value: str, operation: str) -> Decimal:
    if not isinstance(raw_value, str) or not raw_value.strip():
        raise ValueError("Enter a numeric value.")

    value_text = raw_value.strip()
    if _NUMBER_PATTERN.fullmatch(value_text) is None:
        raise ValueError("Enter a valid number.")

    try:
        value = Decimal(value_text)
    except DecimalException as error:
        raise ValueError("Enter a valid number.") from error

    if not value.is_finite():
        raise ValueError("Enter a finite number.")

    try:
        selected_operation = ConversionOperation(operation)
    except (TypeError, ValueError) as error:
        raise ValueError("Select a supported conversion.") from error

    try:
        if selected_operation is ConversionOperation.C_TO_F:
            result = value * Decimal(9) / Decimal(5) + Decimal(32)
        elif selected_operation is ConversionOperation.F_TO_C:
            result = (value - Decimal(32)) * Decimal(5) / Decimal(9)
        elif selected_operation is ConversionOperation.KM_TO_MI:
            result = value * _MILES_PER_KILOMETER
        else:
            result = value * _POUNDS_PER_KILOGRAM

        rounded_result = result.quantize(_RESULT_QUANTUM, rounding=ROUND_HALF_UP)
        if rounded_result.is_zero():
            return Decimal("0.00")
        return rounded_result
    except DecimalException as error:
        raise ValueError("Value is outside the supported numeric range.") from error
