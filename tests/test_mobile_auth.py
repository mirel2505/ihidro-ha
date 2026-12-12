import importlib.util
import sys
from pathlib import Path
import unittest
from unittest.mock import AsyncMock, MagicMock

spec = importlib.util.spec_from_file_location("mobile_auth", Path(__file__).resolve().parents[1] / "custom_components/ihidro_ha/mobile_auth.py")
auth = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = auth
spec.loader.exec_module(auth)


class AuthTests(unittest.IsolatedAsyncioTestCase):
    async def test_login(self):
        client = auth.MobileAuthClient()
        client._post = AsyncMock(side_effect=[{"key": "k", "tokenId": "t"}, {"Table": [{"UtilityAccountNumber": "42", "UserID": 7, "SessionToken": "session"}]}])
        result = await client._login(None, "user", "password", "42")
        self.assertEqual(result.session_token, "session")
        self.assertEqual(result.user_id, "7")
        self.assertNotIn("session", repr(result))
        self.assertEqual(client._post.await_args.args[-1], "Basic azp0")

    async def test_missing_bootstrap(self):
        client = auth.MobileAuthClient()
        client._post = AsyncMock(return_value={})
        with self.assertRaises(auth.MobileAuthError):
            await client._login(None, "user", "pass", "42")
        self.assertEqual(client._post.await_count, 1)

    async def test_challenge_no_token(self):
        client = auth.MobileAuthClient()
        client._post = AsyncMock(side_effect=[{"key": "k", "tokenId": "t"}, {"Table": [{"UtilityAccountNumber": "42", "UserID": 7}]}])
        with self.assertRaises(auth.MobileAuthError):
            await client._login(None, "user", "pass", "42")

    async def test_wrong_contract(self):
        client = auth.MobileAuthClient()
        client._post = AsyncMock(side_effect=[{"key": "k", "tokenId": "t"}, {"Table": []}])
        with self.assertRaises(auth.MobileAuthError):
            await client._login(None, "user", "pass", "42")

    async def test_https_no_redirect(self):
        session = MagicMock()
        response = AsyncMock()
        response.status = 302
        session.post.return_value.__aenter__.return_value = response
        with self.assertRaises(auth.MobileAuthError):
            await auth.MobileAuthClient()._post(session, "/API/UserLogin/GetId", {})
        self.assertTrue(session.post.call_args.kwargs["ssl"])
        self.assertFalse(session.post.call_args.kwargs["allow_redirects"])
        response.json.assert_not_awaited()

    async def test_envelope(self):
        self.assertEqual(auth._data({"result": {"Data": {"key": "k"}}}), {"key": "k"})
        with self.assertRaises(auth.MobileAuthError):
            auth._data({"result": {"Message": "private"}})

    async def test_missing_credentials(self):
        with self.assertRaises(ValueError):
            await auth.MobileAuthClient().login("", "p", "42")
