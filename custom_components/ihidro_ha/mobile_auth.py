"""Experimental native mobile login; no live validation or OTP support."""
import base64
from datetime import datetime
from collections.abc import Mapping
from dataclasses import dataclass, field

import aiohttp

BASE = "https://hidroelectrica-svc.smartcmobile.com"


class MobileAuthError(RuntimeError):
    """Login failed or the provider returned an unsupported challenge."""


@dataclass(frozen=True)
class MobileCredentials:
    account: str = field(repr=False)
    user_id: str = field(repr=False)
    session_token: str = field(repr=False)


def _data(body):
    if isinstance(body, Mapping) and isinstance(body.get("result"), Mapping):
        data = body["result"].get("Data")
        if isinstance(data, Mapping):
            return data
    raise MobileAuthError("Unsupported provider response or challenge")


def _required(value):
    if not isinstance(value, str) or not value.strip():
        raise MobileAuthError("Missing session field")
    return value


class MobileAuthClient:
    """Use a dedicated cookie session; server-issued bootstrap values only."""
    async def login(self, username, password, account):
        if not all(isinstance(v, str) and v.strip() for v in (username, password, account)):
            raise ValueError("Credentials and contract are required")
        timeout = aiohttp.ClientTimeout(total=30)
        async with aiohttp.ClientSession(timeout=timeout, trust_env=False) as session:
            return await self._login(session, username.strip(), password, account.strip())

    async def _post(self, session, path, payload, authorization=None):
        headers = {"Accept": "application/json", "SourceType": "0", "User-Agent": "iHidro HA/0.1.0"}
        if authorization is not None:
            headers["Authorization"] = authorization
        try:
            async with session.post(BASE + path, json=payload, headers=headers,
                                    ssl=True, allow_redirects=False) as response:
                if response.status != 200:
                    raise MobileAuthError("Provider rejected request")
                return _data(await response.json())
        except (aiohttp.ClientError, TimeoutError, ValueError):
            raise MobileAuthError("Provider communication failed") from None

    async def _login(self, session, username, password, account):
        bootstrap = await self._post(session, "/API/UserLogin/GetId", {})
        key = _required(bootstrap.get("key"))
        token_id = _required(bootstrap.get("tokenId"))
        encoded = base64.b64encode(f"{key}:{token_id}".encode()).decode("ascii")
        data = await self._post(session, "/API/UserLogin/ValidateUserLogin", {
            "UserId": username, "password": password, "LanguageCode": "RO",
            "UpdatedDate": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
        }, "Basic " + encoded)
        rows = data.get("Table")
        if not isinstance(rows, list):
            raise MobileAuthError("Login or additional verification not supported")
        matching = [r for r in rows if isinstance(r, Mapping) and str(r.get("UtilityAccountNumber")) == account]
        if len(matching) != 1:
            raise MobileAuthError("Contract not uniquely identified or verification required")
        row = matching[0]
        return MobileCredentials(account, _required(str(row.get("UserID") or "")), _required(row.get("SessionToken")))
