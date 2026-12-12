import importlib.util
import sys
from pathlib import Path
import unittest
from unittest.mock import AsyncMock, MagicMock

spec = importlib.util.spec_from_file_location("mobile_auth", Path(__file__).resolve().parents[1] / "custom_components/ihidro_ha/mobile_auth.py")
auth = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = auth
spec.loader.exec_module(auth)


def row(account="42", token="SECRET"):
    return {"UtilityAccountNumber": account, "UserID": 7, "SessionToken": token}


class AuthTests(unittest.IsolatedAsyncioTestCase):
    async def test_login_without_uan(self):
        client = auth.MobileAuthClient()
        client._post = AsyncMock(side_effect=[{"key": "k", "tokenId": "t"}, {"Table": [row(), row("43"), row()]}])
        result = await client._login(None, "user", "password")
        self.assertEqual(result.contract_count, 2)
        self.assertNotIn("SECRET", repr(result))
        self.assertNotIn("UtilityAccountNumber", client._post.await_args.args[2])
        self.assertEqual(client._post.await_args.args[2]["UserId"], "user")
        self.assertEqual(client._post.await_args.args[-1], "Basic azp0")

    async def test_missing_bootstrap(self):
        client = auth.MobileAuthClient()
        client._post = AsyncMock(return_value={})
        with self.assertRaisesRegex(auth.MobileAuthError, "bootstrap"):
            await client._login(None, "user", "pass")
        self.assertEqual(client._post.await_count, 1)

    async def test_response_failures(self):
        for data, code in (({}, "fara_tabel"), ({"Table": []}, "fara_contract"), ({"Table": [row(token=None)]}, "fara_sesiune"), ({"Table": [row(), row("43", "")]}, "fara_sesiune")):
            with self.subTest(code=code):
                client = auth.MobileAuthClient()
                client._post = AsyncMock(side_effect=[{"key": "k", "tokenId": "t"}, data])
                with self.assertRaisesRegex(auth.MobileAuthError, code):
                    await client._login(None, "user", "pass")
                self.assertEqual(client.phase, "autentificare")

    async def test_http_and_no_redirect(self):
        for status, code in ((302, "redirect"), (401, "http_401"), (403, "http_403"), (429, "http_429"), (500, "http_altele")):
            with self.subTest(status=status):
                session = MagicMock()
                response = AsyncMock()
                response.status = status
                session.post.return_value.__aenter__.return_value = response
                with self.assertRaisesRegex(auth.MobileAuthError, code):
                    await auth.MobileAuthClient()._post(session, "/API/UserLogin/GetId", {})
                self.assertTrue(session.post.call_args.kwargs["ssl"])
                self.assertFalse(session.post.call_args.kwargs["allow_redirects"])
                response.json.assert_not_awaited()

    async def test_envelope(self):
        self.assertEqual(auth._data({"result": {"Data": {"key": "k"}}}), {"key": "k"})
        with self.assertRaisesRegex(auth.MobileAuthError, "format"):
            auth._data({"result": {"Message": "private"}})

    async def test_missing_credentials(self):
        with self.assertRaises(ValueError):
            await auth.MobileAuthClient().login("", "p")

    async def test_invalid_error_redacted(self):
        self.assertEqual(str(auth.MobileAuthError("PRIVATE")), "format")

    async def test_table_variants(self):
        import json
        for table in (row(), json.dumps(row()), json.dumps([row()]), [row()]):
            client = auth.MobileAuthClient()
            client._post = AsyncMock(side_effect=[{"key": "k", "tokenId": "t"}, {"Table": table}])
            self.assertEqual((await client._login(None, "user", "pass")).contract_count, 1)

    async def test_invalid_table(self):
        for table in ("PRIVATE", "null", "123", [1], True):
            client = auth.MobileAuthClient()
            client._post = AsyncMock(side_effect=[{"key": "k", "tokenId": "t"}, {"Table": table}])
            with self.assertRaisesRegex(auth.MobileAuthError, "tabel_invalid"):
                await client._login(None, "user", "pass")

    async def test_factor_stops_even_with_session(self):
        for flag in (True, "true", 1, None, "unknown"):
            client = auth.MobileAuthClient()
            client._post = AsyncMock(side_effect=[{"key": "k", "tokenId": "t"}, {"Table": [{**row(), "IsTwoFactor": flag}]}])
            with self.assertRaisesRegex(auth.MobileAuthError, "verificare_2fa"):
                await client._login(None, "user", "pass")

    async def test_shape_does_not_expose_values(self):
        client = auth.MobileAuthClient()
        client._post = AsyncMock(side_effect=[{"key": "k", "tokenId": "t"}, {"Status": 12345, "Message": "PRIVATE", "Table1": [], "secret-key": "SECRET"}])
        with self.assertRaisesRegex(auth.MobileAuthError, "fara_tabel"):
            await client._login(None, "user", "pass")
        self.assertEqual(client.response_summary, "Table: absent; Table1: lista; Table2: absent; Status: alt tip; Message: text; IsTwoFactor: absent; Stare date: alt cod")

    def test_payload_username_and_metadata(self):
        from unittest.mock import patch
        with patch.object(auth.time, "timezone", -7200):
            data = auth._login_payload("  normal.user  ", " p ")
        self.assertEqual(data, {"UserId": "normal.user", "password": " p ",
                               "LanguageCode": "RO", "UpdatedDate": "", "LUpdHideShow": "",
                               "TimeOffSet": "120", "Browser": "NA"})

    def test_status_hint_bounded(self):
        for value in ("PRIVATE", 123456789, {"secret": "PRIVATE"}, "1234", None):
            self.assertEqual(auth._status_hint({"Status": value}), "alt cod")
        self.assertEqual(auth._status_hint({"Status": 0}), "0")
        self.assertEqual(auth._status_hint({"Status": False}), "fals")
        self.assertEqual(auth._status_hint({}), "absent")

    async def test_result_summary_no_messages(self):
        session = MagicMock()
        response = AsyncMock()
        response.status = 200
        response.json.return_value = {"result": {"Status": 1, "Message": "PRIVATE", "Data": {}}}
        session.post.return_value.__aenter__.return_value = response
        client = auth.MobileAuthClient()
        self.assertEqual(await client._post(session, "/API/UserLogin/GetId", {}), {})
        self.assertEqual(client.envelope_summary, "Stare rezultat: 1; Message: text")
