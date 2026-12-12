"""Decode statically observed iHidro billing fields; no live schema guarantee."""
import json
from collections.abc import Mapping


class BillingFormatError(ValueError):
    """Billing payload is malformed or has an unrecognized structure."""


def _text(value):
    if value is None or value == "":
        return None
    if not isinstance(value, str):
        raise BillingFormatError("Expected text in billing response")
    value = value.strip()
    return None if not value or value.lower() == "null" else value


def parse_billing_payload(payload):
    """Preserve raw text; never infer currency, dates, status success or zero."""
    try:
        data = json.loads(payload) if isinstance(payload, str) else payload
        if not isinstance(data, Mapping):
            raise BillingFormatError("Expected billing object")
        keys = {"invoice_number": "invoicenumber", "bill_amount_raw": "billamount",
                "due_date_raw": "duedate", "remaining_balance_raw": "rembalance"}
        if not any(key in data for key in (*keys.values(), "Table1")):
            raise BillingFormatError("Unrecognized billing object")
        result = {name: _text(data.get(key)) for name, key in keys.items()}
        table = data.get("Table1")
        if isinstance(table, str):
            table = json.loads(table) if table.strip() else None
        if table is None:
            table = []
        if not isinstance(table, list) or any(not isinstance(row, Mapping) for row in table):
            raise BillingFormatError("Expected billing table rows")
        result["statuses"] = [_text(row.get("Status")) for row in table if "Status" in row]
        # Detail rows are not aggregated: there can be conflicting or repeated values.
        detail = {"billing_date_raw": "BillingDate", "last_payment_date_raw": "LastPaymentDate",
                  "last_payment_amount_raw": "LastPaymentAmount"}
        result["details"] = [{name: _text(row.get(key)) if key != "LastPaymentAmount" else row.get(key)
                              for name, key in detail.items()}
                             for row in table if any(key in row for key in detail.values())]
        for row in result["details"]:
            value = row["last_payment_amount_raw"]
            if value is not None and type(value) not in (int, float, str):
                raise BillingFormatError("Invalid payment amount")
        return result
    except (json.JSONDecodeError, TypeError) as exc:
        raise BillingFormatError("Malformed billing JSON") from exc
