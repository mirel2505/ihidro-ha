"""Diagnostic experimental; fără stocare, citire de date sau suport OTP real."""
import base64
import json
from datetime import datetime
from collections.abc import Mapping
from dataclasses import dataclass

import aiohttp

BASE = "https://hidroelectrica-svc.smartcmobile.com"
ERROR_CODES = frozenset({"http_401", "http_403", "http_429", "http_altele", "redirect", "conexiune", "timp", "format", "bootstrap", "fara_tabel", "fara_contract", "fara_sesiune", "tabel_invalid", "verificare_2fa"})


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


def _shape(data, key):
    if key not in data:
        return "absent"
    value = data[key]
    if value is None:
        return "nul"
    if isinstance(value, list):
        return "lista"
    if isinstance(value, Mapping):
        return "obiect"
    if isinstance(value, str):
        return "text"
    return "alt tip"


def _summary(data):
    # Fixed field names and types only; never values or unknown field names.
    return "; ".join(f"{key}: {_shape(data, key)}" for key in ("Table", "Table1", "Table2", "Status", "Message", "IsTwoFactor"))


def _rows(data):
    if "Table" not in data or data["Table"] is None:
        raise MobileAuthError("fara_tabel")
    rows = data["Table"]
    if isinstance(rows, str):
        try:
            rows = json.loads(rows)
        except (ValueError, RecursionError):
            raise MobileAuthError("tabel_invalid") from None
    if isinstance(rows, Mapping):
        rows = [rows]
    if not isinstance(rows, list) or any(not isinstance(row, Mapping) for row in rows):
        raise MobileAuthError("tabel_invalid")
    return rows


def _factor_enabled(row):
    # IsTwoFactor is read as a boolean in the APK; unknown values are not trusted.
    if "IsTwoFactor" not in row:
        return False
    value = row["IsTwoFactor"]
    return not (value is False or (type(value) is int and value == 0) or (isinstance(value, str) and value.strip().lower() in ("false", "0")))


class MobileAuthClient:
    def __init__(self):
        self.phase = "initializare"
        self.response_summary = ""

    async def login(self, username, password):
        if not _nonempty(username) or not _nonempty(password):
            raise ValueError("Date obligatorii")
        timeout = aiohttp.ClientTimeout(total=30)
        async with aiohttp.ClientSession(timeout=timeout, trust_env=False) as session:
            return await self._login(session, username.strip(), password)

    async def _post(self, session, path, payload, authorization=None):
        headers = {"Accept": "application/json", "SourceType": "0", "User-Agent": "iHidro HA/0.1.3"}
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
        self.response_summary = ""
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
        self.response_summary = _summary(data)
        if _factor_enabled(data):
            raise MobileAuthError("verificare_2fa")
        rows = _rows(data)
        if any(_factor_enabled(row) for row in rows):
            raise MobileAuthError("verificare_2fa")
        contracts = [row for row in rows if isinstance(row, Mapping) and _identifier(row.get("UtilityAccountNumber"))]
        if not contracts:
            raise MobileAuthError("fara_contract")
        if any(not _identifier(row.get("UserID")) or not _nonempty(row.get("SessionToken")) for row in contracts):
            raise MobileAuthError("fara_sesiune")
        return LoginEvidence(len({_identifier(row["UtilityAccountNumber"]) for row in contracts}))
