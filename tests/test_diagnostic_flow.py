"""Isolated flow tests using HA/voluptuous stubs; no network or HA runtime."""
import importlib
from pathlib import Path
import sys
import types
import unittest
from unittest.mock import AsyncMock, patch

ROOT = Path(__file__).resolve().parents[1]


class FakeConfigFlow:
    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__()

    def async_abort(self, *, reason):
        return {"type": "abort", "reason": reason}

    def async_show_form(self, *, step_id, data_schema, errors):
        return {"type": "form", "step_id": step_id, "errors": errors}


def load_flow():
    names = ("homeassistant", "homeassistant.config_entries", "homeassistant.helpers", "homeassistant.helpers.selector", "voluptuous")
    modules = {name: types.ModuleType(name) for name in names}
    modules["homeassistant"].config_entries = modules["homeassistant.config_entries"]
    modules["homeassistant.config_entries"].ConfigFlow = FakeConfigFlow
    sel = modules["homeassistant.helpers.selector"]
    sel.TextSelector = lambda config: config
    sel.TextSelectorConfig = lambda **kwargs: kwargs
    sel.TextSelectorType = types.SimpleNamespace(PASSWORD="password")
    vol = modules["voluptuous"]
    vol.Schema = lambda data: data
    vol.Required = lambda key, **kwargs: key
    with patch.dict(sys.modules, modules):
        sys.path.insert(0, str(ROOT))
        try:
            return importlib.import_module("custom_components.ihidro_ha.config_flow")
        finally:
            sys.path.pop(0)


flow = load_flow()
DATA = {"username": "test@example.invalid", "password": "PRIVATE", "account": "42", "confirm": True}


class DiagnosticTests(unittest.IsolatedAsyncioTestCase):
    async def test_initial_form_no_network(self):
        with patch.object(flow.DiagnosticAuthClient, "login", new_callable=AsyncMock) as login:
            result = await flow.IHidroDiagnosticFlow().async_step_user()
            self.assertEqual(result["type"], "form")
            login.assert_not_awaited()

    async def test_confirmation_required(self):
        with patch.object(flow.DiagnosticAuthClient, "login", new_callable=AsyncMock) as login:
            result = await flow.IHidroDiagnosticFlow().async_step_user({**DATA, "confirm": False})
            self.assertEqual(result["errors"]["base"], "confirmation_required")
            login.assert_not_awaited()

    async def test_missing_fields(self):
        with patch.object(flow.DiagnosticAuthClient, "login", new_callable=AsyncMock) as login:
            result = await flow.IHidroDiagnosticFlow().async_step_user({**DATA, "password": ""})
            self.assertEqual(result["errors"]["base"], "missing_fields")
            login.assert_not_awaited()

    async def test_success_only_status(self):
        with patch.object(flow.DiagnosticAuthClient, "login", new_callable=AsyncMock, return_value=flow.MobileCredentials("42", "USER_PRIVATE", "TOKEN_PRIVATE")) as login:
            result = await flow.IHidroDiagnosticFlow().async_step_user(DATA)
            self.assertEqual(result, {"type": "abort", "reason": "diagnostic_success"})
            login.assert_awaited_once_with(DATA["username"], DATA["password"], DATA["account"])

    async def test_wrong_contract(self):
        with patch.object(flow.DiagnosticAuthClient, "login", new_callable=AsyncMock, return_value=flow.MobileCredentials("99", "u", "t")):
            self.assertEqual((await flow.IHidroDiagnosticFlow().async_step_user(DATA))["reason"], "diagnostic_unverified")

    async def test_bootstrap_failure(self):
        with patch.object(flow.DiagnosticAuthClient, "login", new_callable=AsyncMock, side_effect=flow.MobileAuthError("SECRET")):
            self.assertEqual(await flow.IHidroDiagnosticFlow().async_step_user(DATA), {"type":"abort", "reason":"diagnostic_bootstrap"})

    async def test_login_failure(self):
        async def reject(client, *args):
            client.phase = "login"
            raise flow.MobileAuthError("SECRET")
        with patch.object(flow.DiagnosticAuthClient, "login", reject):
            self.assertEqual(await flow.IHidroDiagnosticFlow().async_step_user(DATA), {"type":"abort", "reason":"diagnostic_unverified"})

    async def test_timeout(self):
        with patch.object(flow.DiagnosticAuthClient, "login", new_callable=AsyncMock, side_effect=TimeoutError("SECRET")):
            self.assertEqual((await flow.IHidroDiagnosticFlow().async_step_user(DATA))["reason"], "diagnostic_timeout")

    async def test_unexpected_error_is_sanitized(self):
        with patch.object(flow.DiagnosticAuthClient, "login", new_callable=AsyncMock, side_effect=RuntimeError("SECRET")):
            self.assertEqual(await flow.IHidroDiagnosticFlow().async_step_user(DATA), {"type":"abort", "reason":"diagnostic_error"})

    async def test_no_persistent_entry_setup(self):
        spec = importlib.util.spec_from_file_location("diagnostic_init", ROOT / "custom_components/ihidro_ha/__init__.py")
        integration = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(integration)
        self.assertTrue(await integration.async_setup(None, {}))
        self.assertFalse(await integration.async_setup_entry(None, object()))
