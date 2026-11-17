"""Parsing of MIC values while retaining censoring qualifiers."""
from dataclasses import dataclass
import re


@dataclass(frozen=True)
class ParsedMeasurement:
    raw_value: str
    operator: str | None
    numeric_value: float | None


_PATTERN = re.compile(r"^\s*(<=|>=|<|>|=)?\s*([+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?)\s*$")


def parse_mic_value(value: object) -> ParsedMeasurement:
    """Parse a numeric MIC expression; keep < and > qualifiers explicit."""
    raw = "" if value is None else str(value).strip()
    match = _PATTERN.match(raw)
    if not match:
        return ParsedMeasurement(raw_value=raw, operator=None, numeric_value=None)
    number = float(match.group(2))
    if number <= 0:
        return ParsedMeasurement(raw_value=raw, operator=match.group(1) or "=", numeric_value=None)
    return ParsedMeasurement(raw_value=raw, operator=match.group(1) or "=", numeric_value=number)
