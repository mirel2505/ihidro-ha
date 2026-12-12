"""Interpretarea limitată a răspunsului; diagnostic fără date de cont."""
import json
from collections.abc import Mapping


def shape(value):
    if value is None:
        return "nul"
    if isinstance(value, Mapping):
        return "obiect"
    if isinstance(value, list):
        return "listă"
    if isinstance(value, str):
        return "text"
    return "alt tip"


def field_shape(value, key):
    return shape(value[key]) if isinstance(value, Mapping) and key in value else "absent"


def status_hint(value):
    if not isinstance(value, Mapping) or "Status" not in value:
        return "absent"
    status = value["Status"]
    if type(status) is int and -1 <= status <= 5:
        return str(status)
    if isinstance(status, str) and status in ("-1", "0", "1", "2", "3", "4", "5"):
        return status
    if type(status) is bool:
        return "adevărat" if status else "fals"
    return "alt cod"


def content_kind(value):
    if not isinstance(value, str):
        return "necunoscut"
    value = value.split(";", 1)[0].strip().lower()
    if value == "application/json" or value.startswith("application/") and value.endswith("+json"):
        return "JSON"
    return {"text/html": "HTML", "text/plain": "text simplu", "application/xml": "XML", "text/xml": "XML"}.get(value, "alt tip")


def object_value(value):
    if isinstance(value, str) and len(value) <= 524288:
        try:
            value = json.loads(value)
        except (ValueError, RecursionError):
            return None
    return value if isinstance(value, Mapping) else None


def factor_flag(value):
    if not isinstance(value, Mapping) or "IsTwoFactor" not in value:
        return False
    flag = value["IsTwoFactor"]
    return not (flag is False or type(flag) is int and flag == 0 or isinstance(flag, str) and flag.strip().lower() in ("false", "0"))


def inspect_envelope(body):
    """Return recognized data, fixed-field metadata and challenge indicator.

    Never reinterpret a different envelope or an error as successful login.
    Only the existing result/Data path and its JSON-string representation qualify.
    """
    root = object_value(body)
    result = object_value(root.get("result")) if root is not None else None
    data = object_value(result.get("Data")) if result is not None else None
    summary = "; ".join((
        f"Rădăcină: {shape(body)}", f"result: {field_shape(root, 'result')}",
        f"Data: {field_shape(result, 'Data')}", f"Stare rădăcină: {status_hint(root)}",
        f"Stare rezultat: {status_hint(result)}", f"Message: {field_shape(result, 'Message')}",
        f"Table: {field_shape(data, 'Table')}", f"Stare date: {status_hint(data)}",
    ))
    return data, summary, any(factor_flag(value) for value in (root, result, data))
