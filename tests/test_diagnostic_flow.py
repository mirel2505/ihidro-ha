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

    def async_abort(self, *, reason, description_placeholders=None):
        return {"type": "abort", "reason": reason, "description_placeholders": description_placeholders}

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
DATA = {"username": "test-user", "password": "PRIVATE", "confirm": True}


class DiagnosticTests(unittest.IsolatedAsyncioTestCase):
    async def test_initial_form(self):
        with patch.object(flow.MobileAuthClient, "login", new_callable=AsyncMock) as login:
            self.assertEqual((await flow.IHidroDiagnosticFlow().async_step_user())["type"], "form")
            self.assertNotIn("account", flow.SCHEMA)
            login.assert_not_awaited()

    async def test_confirmation(self):
        with patch.object(flow.MobileAuthClient, "login", new_callable=AsyncMock) as login:
            self.assertEqual((await flow.IHidroDiagnosticFlow().async_step_user({**DATA, "confirm": False}))["errors"]["base"], "confirmation_required")
            login.assert_not_awaited()

    async def test_missing_fields(self):
        with patch.object(flow.MobileAuthClient, "login", new_callable=AsyncMock) as login:
            self.assertEqual((await flow.IHidroDiagnosticFlow().async_step_user({**DATA, "password": ""}))["errors"]["base"], "missing_fields")
            login.assert_not_awaited()

    async def test_success_without_account(self):
        with patch.object(flow.MobileAuthClient, "login", new_callable=AsyncMock, return_value=flow.LoginEvidence(2)) as login:
            result = await flow.IHidroDiagnosticFlow().async_step_user(DATA)
            self.assertEqual(result["reason"], "diagnostic_success")
            self.assertEqual(result["description_placeholders"], {"count": "2"})
            login.assert_awaited_once_with(DATA["username"], DATA["password"])

    async def test_empty_evidence(self):
        with patch.object(flow.MobileAuthClient, "login", new_callable=AsyncMock, return_value=flow.LoginEvidence(0)):
            self.assertEqual((await flow.IHidroDiagnosticFlow().async_step_user(DATA))["reason"], "diagnostic_error")

    async def test_bootstrap(self):
        with patch.object(flow.MobileAuthClient, "login", new_callable=AsyncMock, side_effect=flow.MobileAuthError("http_403")):
            self.assertEqual((await flow.IHidroDiagnosticFlow().async_step_user(DATA))["reason"], "initializare_http_403")

    async def test_login_phase(self):
        async def reject(client, *args):
            client.phase = "autentificare"
            raise flow.MobileAuthError("fara_sesiune")
        with patch.object(flow.MobileAuthClient, "login", reject):
            self.assertEqual((await flow.IHidroDiagnosticFlow().async_step_user(DATA))["reason"], "autentificare_fara_sesiune")

    async def test_timeout(self):
        with patch.object(flow.MobileAuthClient, "login", new_callable=AsyncMock, side_effect=TimeoutError("PRIVATE")):
            self.assertEqual((await flow.IHidroDiagnosticFlow().async_step_user(DATA))["reason"], "diagnostic_timeout")

    async def test_error_sanitized(self):
        with patch.object(flow.MobileAuthClient, "login", new_callable=AsyncMock, side_effect=RuntimeError("PRIVATE")):
            self.assertEqual((await flow.IHidroDiagnosticFlow().async_step_user(DATA))["reason"], "diagnostic_error")

    async def test_no_persistence(self):
        spec = importlib.util.spec_from_file_location("diagnostic_init", ROOT / "custom_components/ihidro_ha/__init__.py")
        integration = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(integration)
        self.assertTrue(await integration.async_setup(None, {}))
        self.assertFalse(await integration.async_setup_entry(None, object()))

    async def test_schema_details(self):
        async def reject(client, *args):
            client.phase = "autentificare"
            client.response_summary = "Table: absent; Message: text"
            raise flow.MobileAuthError("fara_tabel")
        with patch.object(flow.MobileAuthClient, "login", reject):
            result = await flow.IHidroDiagnosticFlow().async_step_user(DATA)
            self.assertEqual(result["reason"], "autentificare_fara_tabel_detalii")
            self.assertEqual(result["description_placeholders"], {"schema": "Table: absent; Message: text"})
