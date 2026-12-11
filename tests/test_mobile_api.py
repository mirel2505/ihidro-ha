"""Offline tests; no account, HA runtime, network or real API schema."""
import importlib.util
from pathlib import Path
import unittest
from unittest.mock import AsyncMock

path = Path(__file__).resolve().parents[1] / "custom_components" / "ihidro_ha" / "mobile_api.py"
spec = importlib.util.spec_from_file_location("mobile_api", path)
api = importlib.util.module_from_spec(spec)
spec.loader.exec_module(api)


class MobileReadTests(unittest.IsolatedAsyncioTestCase):
    async def test_no_live_transport(self):
        with self.assertRaises(api.ProtocolNotValidated):
            await api.MobileReadAdapter().read("bill")

    async def test_all_read_routes(self):
        transport = AsyncMock(return_value={"fixture": True})
        client = api.MobileReadAdapter(fixture_transport=transport)
        for operation, route in api.READ_ROUTES.items():
            with self.subTest(operation=operation):
                self.assertEqual(await client.read(operation, {"example": 1}), {"fixture": True})
                transport.assert_awaited_with(api.BASE_URL + route, {"example": 1})

    async def test_reject_writes_and_arbitrary_urls(self):
        transport = AsyncMock()
        client = api.MobileReadAdapter(fixture_transport=transport)
        for operation in ("submit_meter_read", "payment", "https://example.com", "login"):
            with self.subTest(operation=operation), self.assertRaises(ValueError):
                await client.read(operation)
        transport.assert_not_awaited()

    async def test_payload_type(self):
        transport = AsyncMock()
        with self.assertRaises(TypeError):
            await api.MobileReadAdapter(fixture_transport=transport).read("bill", [1])
        transport.assert_not_awaited()

    async def test_default_payload(self):
        transport = AsyncMock()
        await api.MobileReadAdapter(fixture_transport=transport).read("bill")
        transport.assert_awaited_once_with(api.BASE_URL + api.READ_ROUTES["bill"], {})

    async def test_transport_failure_not_suppressed(self):
        transport = AsyncMock(side_effect=TimeoutError)
        with self.assertRaises(TimeoutError):
            await api.MobileReadAdapter(fixture_transport=transport).read("usage")

    def test_routes_immutable(self):
        with self.assertRaises(TypeError):
            api.READ_ROUTES["payment"] = "/payment"


if __name__ == "__main__":
    unittest.main()
