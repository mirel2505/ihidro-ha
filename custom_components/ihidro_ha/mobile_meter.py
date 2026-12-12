"""Experimental meter history and reading window parser; no writes or network."""
import json
from collections.abc import Mapping


class MeterFormatError(ValueError):
    """Invalid meter response."""


def _decode(payload):
    try:
        return json.loads(payload) if isinstance(payload, str) else payload
    except (ValueError, TypeError) as exc:
        raise MeterFormatError("Invalid JSON") from exc


def _text(value):
    if value is None or value == "" or value == "null":
        return None
    if not isinstance(value, str):
        raise MeterFormatError("Expected text")
    return value


def parse_meter_history(payload):
    """Keep every register and row; do not infer units or combine counters."""
    rows = _decode(payload)
    if not isinstance(rows, list) or any(not isinstance(row, Mapping) for row in rows):
        raise MeterFormatError("Expected history rows")
    result = []
    for row in rows:
        index = row.get("Index")
        if index is not None and type(index) not in (int, str):
            raise MeterFormatError("Invalid index")
        result.append({**{key: _text(row.get(key)) for key in (
            "POD", "CounterSeries", "RegisterDescription", "Registers", "ReadingType", "Date"
        )}, "Index": index if index not in ("", "null") else None})
    return result


def parse_reading_window(payload):
    """Expose raw dates and server flag; never authorize submission."""
    data = _decode(payload)
    keys = ("OpeningDate", "ClosingDate", "NextMonthOpeningDate", "NextMonthClosingDate", "Is_Window_Open")
    if not isinstance(data, Mapping) or not any(key in data for key in keys):
        raise MeterFormatError("Unrecognized reading window")
    return {key: _text(data.get(key)) for key in keys}
