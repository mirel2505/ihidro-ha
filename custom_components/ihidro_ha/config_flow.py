"""Explicit, one-shot diagnostic config flow. Never creates a config entry."""
import asyncio

import voluptuous as vol
from homeassistant import config_entries
from homeassistant.helpers.selector import TextSelector, TextSelectorConfig, TextSelectorType

from .mobile_auth import MobileAuthClient, MobileAuthError, MobileCredentials

DOMAIN = "ihidro_ha"

SCHEMA = vol.Schema({
    vol.Required("username"): TextSelector(TextSelectorConfig()),
    vol.Required("password"): TextSelector(TextSelectorConfig(type=TextSelectorType.PASSWORD)),
    vol.Required("account"): TextSelector(TextSelectorConfig()),
    vol.Required("confirm", default=False): bool,
})


class DiagnosticAuthClient(MobileAuthClient):
    """Record only a fixed phase label, never response data or credentials."""
    phase = "bootstrap"

    async def _post(self, session, path, payload, authorization=None):
        if path == "/API/UserLogin/ValidateUserLogin":
            self.phase = "login"
        return await super()._post(session, path, payload, authorization)


class IHidroDiagnosticFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Test a login on request only, and discard the result except for status."""
    VERSION = 1

    async def async_step_user(self, user_input=None):
        errors = {}
        if user_input is not None:
            if user_input.get("confirm") is not True:
                errors["base"] = "confirmation_required"
            elif not all(isinstance(user_input.get(k), str) and user_input[k].strip()
                         for k in ("username", "password", "account")):
                errors["base"] = "missing_fields"
            else:
                client = DiagnosticAuthClient()
                try:
                    async with asyncio.timeout(65):
                        result = await client.login(
                            user_input["username"], user_input["password"], user_input["account"])
                    if (isinstance(result, MobileCredentials) and result.session_token.strip()
                            and result.user_id.strip() and result.account == user_input["account"].strip()):
                        return self.async_abort(reason="diagnostic_success")
                    return self.async_abort(reason="diagnostic_unverified")
                except TimeoutError:
                    return self.async_abort(reason="diagnostic_timeout")
                except MobileAuthError:
                    reason = "diagnostic_bootstrap" if client.phase == "bootstrap" else "diagnostic_unverified"
                    return self.async_abort(reason=reason)
                except Exception:
                    return self.async_abort(reason="diagnostic_error")
        return self.async_show_form(step_id="user", data_schema=SCHEMA, errors=errors)
