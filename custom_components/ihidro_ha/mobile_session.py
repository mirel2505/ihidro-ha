"""Provider-independent mobile session state machine (offline only)."""
from asyncio import Lock
from enum import Enum, auto
from typing import Protocol


class State(Enum):
    SIGNED_OUT = auto()
    OTP_REQUIRED = auto()
    AUTHENTICATED = auto()


class SessionError(RuntimeError):
    """Invalid session transition or unavailable authenticated session."""


class AuthBackend(Protocol):
    """An authorized backend owns credentials, challenges and session tokens."""
    async def login(self, username: str, password: str) -> State: ...
    async def verify_otp(self, code: str) -> State: ...
    async def clear(self) -> None: ...


class MobileSession:
    def __init__(self, backend: AuthBackend):
        self._backend = backend
        self._state = State.SIGNED_OUT
        self._lock = Lock()

    @property
    def state(self) -> State:
        return self._state

    async def _reset(self) -> None:
        self._state = State.SIGNED_OUT
        await self._backend.clear()

    async def _accept(self, result: State) -> State:
        if result is State.AUTHENTICATED or result is State.OTP_REQUIRED:
            self._state = result
            return result
        await self._reset()
        if result is not State.SIGNED_OUT:
            raise SessionError("Unexpected authentication result")
        return self._state

    async def login(self, username: str, password: str) -> State:
        if not username.strip() or not password:
            raise ValueError("Credentials required")
        async with self._lock:
            await self._reset()
            try:
                result = await self._backend.login(username.strip(), password)
            except BaseException:
                await self._reset()
                raise
            return await self._accept(result)

    async def verify_otp(self, code: str) -> State:
        if not code.strip():
            raise ValueError("OTP required")
        async with self._lock:
            if self._state is not State.OTP_REQUIRED:
                raise SessionError("No pending OTP challenge")
            try:
                result = await self._backend.verify_otp(code.strip())
            except BaseException:
                await self._reset()
                raise
            return await self._accept(result)

    async def invalidate(self) -> None:
        async with self._lock:
            await self._reset()

    def require_authenticated(self) -> None:
        if self._state is not State.AUTHENTICATED:
            raise SessionError("Authentication required")
