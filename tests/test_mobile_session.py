import importlib.util
from pathlib import Path
import unittest
from unittest.mock import AsyncMock

path = Path(__file__).resolve().parents[1] / "custom_components" / "ihidro_ha" / "mobile_session.py"
spec = importlib.util.spec_from_file_location("mobile_session", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
MobileSession, State, SessionError = module.MobileSession, module.State, module.SessionError


class SessionTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.backend = AsyncMock()
        self.session = MobileSession(self.backend)

    async def test_login_success(self):
        self.backend.login.return_value = State.AUTHENTICATED
        self.assertIs(await self.session.login('user', 'pass'), State.AUTHENTICATED)
        self.session.require_authenticated()

    async def test_otp_required_and_success(self):
        self.backend.login.return_value = State.OTP_REQUIRED
        await self.session.login('user', 'pass')
        with self.assertRaises(SessionError):
            self.session.require_authenticated()
        self.backend.verify_otp.return_value = State.AUTHENTICATED
        self.assertIs(await self.session.verify_otp('123456'), State.AUTHENTICATED)

    async def test_otp_without_challenge(self):
        with self.assertRaises(SessionError):
            await self.session.verify_otp('123456')
        self.backend.verify_otp.assert_not_awaited()

    async def test_rejected_login(self):
        self.backend.login.return_value = State.SIGNED_OUT
        self.assertIs(await self.session.login('user', 'wrong'), State.SIGNED_OUT)
        with self.assertRaises(SessionError):
            self.session.require_authenticated()

    async def test_timeout_clears_session(self):
        self.backend.login.return_value = State.OTP_REQUIRED
        await self.session.login('user', 'pass')
        self.backend.verify_otp.side_effect = TimeoutError
        with self.assertRaises(TimeoutError):
            await self.session.verify_otp('123456')
        self.assertIs(self.session.state, State.SIGNED_OUT)

    async def test_expiry(self):
        self.backend.login.return_value = State.AUTHENTICATED
        await self.session.login('user', 'pass')
        await self.session.invalidate()
        with self.assertRaises(SessionError):
            self.session.require_authenticated()

    async def test_invalid_result(self):
        self.backend.login.return_value = True
        with self.assertRaises(SessionError):
            await self.session.login('user', 'pass')
        self.assertIs(self.session.state, State.SIGNED_OUT)

    async def test_missing_credentials(self):
        with self.assertRaises(ValueError):
            await self.session.login('', 'pass')
        self.backend.login.assert_not_awaited()

    async def test_rejected_otp(self):
        self.backend.login.return_value = State.OTP_REQUIRED
        await self.session.login('user', 'pass')
        self.backend.verify_otp.return_value = State.SIGNED_OUT
        self.assertIs(await self.session.verify_otp('bad'), State.SIGNED_OUT)
