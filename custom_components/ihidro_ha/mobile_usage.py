"""Experimental parser for observed mobile usage fields; no live schema guarantee."""
import json
from collections.abc import Mapping


class UsageFormatError(ValueError):
    """Unrecognized or malformed usage payload."""


def _rows(value):
    if isinstance(value, str):
        value = json.loads(value)
    if not isinstance(value, list) or any(not isinstance(row, Mapping) for row in value):
        raise UsageFormatError("Expected usage rows")
    return value


def _select(row, keys):
    result = {}
    for key in keys:
        value = row.get(key)
        if value is not None and not isinstance(value, str):
            raise UsageFormatError("Expected text in usage row")
        result[key] = value if value not in ("", "null") else None
    return result


def parse_usage_payload(payload):
    """Keep raw periods and separate import/export values; do not aggregate."""
    try:
        data = json.loads(payload) if isinstance(payload, str) else payload
        if not isinstance(data, Mapping) or "objUsageGenerationResultSetTwo" not in data:
            raise UsageFormatError("Unrecognized usage payload")
        periods = _rows(data["objUsageGenerationResultSetTwo"])
        bounds = _rows(data["objUsageGenerationResultSetOne"]) if "objUsageGenerationResultSetOne" in data else None
        return {
            "periods": [_select(row, ("Month", "Year", "UsageDate", "UsageValue", "GenerationDate", "GenerationValue", "DemandValue", "Hourly", "IsAMI")) for row in periods],
            "bounds": [_select(row, ("FromDate", "ToDate")) for row in bounds] if bounds is not None else None,
        }
    except (json.JSONDecodeError, TypeError) as exc:
        raise UsageFormatError("Malformed usage JSON") from exc
