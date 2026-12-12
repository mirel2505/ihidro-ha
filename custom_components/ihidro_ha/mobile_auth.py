"""Diagnostic experimental; fără stocare, citire de date sau suport OTP real."""
import base64
from datetime import datetime
from collections.abc import Mapping
from dataclasses import dataclass

import aiohttp

BASE = "https://hidroelectrica-svc.smartcmobile.com"
ERROR_CODES = frozenset({"http_401", "http_403", "http_429", "http_altele", "redirect", "conexiune", "timp", "format", "bootstrap", "fara_tabel", "fara_contract", "fara_sesiune"})


class MobileAuthError(RuntimeError):
    def __init__(self, code):
        self.code = code if code in ERROR_CODES else "format"
        super().__init__(self.code)


@dataclass(frozen=True)
class LoginEvidence:
    contract_count: int


def _data(body):
    if isinstance(body, Mapping) and isinstance(body.get("result"), Mapping):
        data = body["result"].get("Data")
        if isinstance(data, Mapping):
            return data
    raise MobileAuthError("format")


def _nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def _identifier(value):
    return value.strip() if _nonempty(value) else str(value) if type(value) is int and value > 0 else None


class MobileAuthClient:
    def __init__(self):
        self.phase = "initializare"

    async def login(self, username, password):
        if not _nonempty(username) or not _nonempty(password):
            raise ValueError("Date obligatorii")
        timeout = aiohttp.ClientTimeout(total=30)
        async with aiohttp.ClientSession(timeout=timeout, trust_env=False) as session:
            return await self._login(session, username.strip(), password)

    async def _post(self, session, path, payload, authorization=None):
        headers = {"Accept": "application/json", "SourceType": "0", "User-Agent": "iHidro HA/0.1.2"}
        if authorization is not None:
            headers["Authorization"] = authorization
        try:
            async with session.post(BASE + path, json=payload, headers=headers,
                                    ssl=True, allow_redirects=False) as response:
                status = response.status
                if status != 200:
                    code = f"http_{status}" if status in (401, 403, 429) else "redirect" if 300 <= status < 400 else "http_altele"
                    raise MobileAuthError(code)
                try:
                    body = await response.json()
                except (ValueError, aiohttp.ContentTypeError):
                    raise MobileAuthError("format") from None
                return _data(body)
        except TimeoutError:
            raise MobileAuthError("timp") from None
        except aiohttp.ClientError:
            raise MobileAuthError("conexiune") from None

    async def _login(self, session, username, password):
        self.phase = "initializare"
        bootstrap = await self._post(session, "/API/UserLogin/GetId", {})
        key, token_id = bootstrap.get("key"), bootstrap.get("tokenId")
        if not _nonempty(key) or not _nonempty(token_id):
            raise MobileAuthError("bootstrap")
        encoded = base64.b64encode(f"{key}:{token_id}".encode()).decode("ascii")
        self.phase = "autentificare"
        data = await self._post(session, "/API/UserLogin/ValidateUserLogin", {
            "UserId": username, "password": password, "LanguageCode": "RO",
            "UpdatedDate": datetime.now().strftime("%m/%d/%Y %H:%M:%S"),
        }, "Basic " + encoded)
        rows = data.get("Table")
        if not isinstance(rows, list):
            raise MobileAuthError("fara_tabel")
        contracts = [row for row in rows if isinstance(row, Mapping) and _identifier(row.get("UtilityAccountNumber"))]
        if not contracts:
            raise MobileAuthError("fara_contract")
        if any(not _identifier(row.get("UserID")) or not _nonempty(row.get("SessionToken")) for row in contracts):
            raise MobileAuthError("fara_sesiune")
        return LoginEvidence(len({_identifier(row["UtilityAccountNumber"]) for row in contracts}))
