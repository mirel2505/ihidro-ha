"""Experimental mobile read adapter; no live HTTP or authentication yet."""
from collections.abc import Awaitable, Callable, Mapping
from types import MappingProxyType
from typing import Any

BASE_URL = "https://hidroelectrica-svc.smartcmobile.com"
READ_ROUTES = MappingProxyType({
    "bill": "/Service/Billing/GetBill",
    "bill_pdf": "/Service/Billing/GetBillPDF",
    "invoice_history": "/Service/Billing/GetBillingHistoryList",
    "unpaid_invoices": "/Service/Billing/GetUnpaidInvoiceDetailList",
    "usage": "/Service/Usage/GetUsageGeneration",
    "rate": "/API/Usage/GetCurrentRate",
    "meter_history": "/Service/IndexHistory/GetMeterReadHistory",
    "reading_window": "/Service/SelfMeterReading/GetWindowDatesGet",
    "pods": "/Service/SelfMeterReading/GetPods",
})


class ProtocolNotValidated(RuntimeError):
    """The provider protocol is not yet validated for live use."""


class MobileReadAdapter:
    """Route read operations through an explicitly supplied test transport."""

    def __init__(self, *, fixture_transport: Callable[[str, dict], Awaitable[Any]] | None = None):
        self._fixture_transport = fixture_transport

    async def read(self, operation: str, payload: Mapping | None = None) -> Any:
        if operation not in READ_ROUTES:
            raise ValueError("Unsupported read operation")
        if self._fixture_transport is None:
            raise ProtocolNotValidated("Live transport is not implemented")
        if payload is not None and not isinstance(payload, Mapping):
            raise TypeError("Payload must be a mapping")
        return await self._fixture_transport(BASE_URL + READ_ROUTES[operation], dict(payload or {}))
