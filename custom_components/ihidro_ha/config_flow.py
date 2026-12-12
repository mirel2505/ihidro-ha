"""Diagnostic manual, fără intrare persistentă."""
import asyncio

import voluptuous as vol
from homeassistant import config_entries
from homeassistant.helpers.selector import TextSelector, TextSelectorConfig, TextSelectorType

from .mobile_auth import ERROR_CODES, LoginEvidence, MobileAuthClient, MobileAuthError

DOMAIN = "ihidro_ha"
SCHEMA = vol.Schema({
    vol.Required("username"): TextSelector(TextSelectorConfig()),
    vol.Required("password"): TextSelector(TextSelectorConfig(type=TextSelectorType.PASSWORD)),
    vol.Required("confirm", default=False): bool,
})


class IHidroDiagnosticFlow(config_entries.ConfigFlow, domain=DOMAIN):
    VERSION = 1

    async def async_step_user(self, user_input=None):
        errors = {}
        if user_input is not None:
            if user_input.get("confirm") is not True:
                errors["base"] = "confirmation_required"
            elif not all(isinstance(user_input.get(k), str) and user_input[k].strip() for k in ("username", "password")):
                errors["base"] = "missing_fields"
            else:
                client = MobileAuthClient()
                try:
                    async with asyncio.timeout(65):
                        result = await client.login(user_input["username"], user_input["password"])
                    if isinstance(result, LoginEvidence) and type(result.contract_count) is int and result.contract_count > 0:
                        return self.async_abort(reason="diagnostic_success", description_placeholders={"count": str(result.contract_count)})
                    return self.async_abort(reason="diagnostic_error")
                except TimeoutError:
                    return self.async_abort(reason="diagnostic_timeout")
                except MobileAuthError as exc:
                    phase = client.phase if client.phase in ("initializare", "autentificare") else "initializare"
                    code = exc.code if exc.code in ERROR_CODES else "format"
                    if code in ("format", "fara_tabel", "tabel_invalid", "fara_contract", "fara_sesiune", "verificare_2fa") and client.response_summary and (phase == "autentificare" or code in ("format", "verificare_2fa")):
                        return self.async_abort(reason=f"{phase}_{code}_detalii", description_placeholders={"schema": client.response_summary})
                    return self.async_abort(reason=f"{phase}_{code}")
                except Exception:
                    return self.async_abort(reason="diagnostic_error")
        return self.async_show_form(step_id="user", data_schema=SCHEMA, errors=errors)
