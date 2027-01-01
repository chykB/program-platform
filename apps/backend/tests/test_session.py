import asyncio
from datetime import UTC, datetime, timedelta
from unittest.mock import Mock

import pytest
from httpx import ASGITransport, AsyncClient

from app.api import session
from app.main import create_app


def test_session_requires_verified_identity(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("PROGRAM_PLATFORM_ENVIRONMENT", "test")
    monkeypatch.setenv(
        "PROGRAM_PLATFORM_DATABASE_URL",
        "postgresql+psycopg://probe@127.0.0.1:1/program_platform_unit",
    )
    monkeypatch.setenv("PROGRAM_PLATFORM_WEB_ORIGIN", "https://127.0.0.1:3000")
    monkeypatch.setenv("PROGRAM_PLATFORM_AUTH_SERVICE_SECRET", "1" * 64)
    validate = Mock()
    monkeypatch.setattr(session, "verify_session", validate)
    proof = session.VerifiedSession(
        accountId="authorized-account",
        sessionId="internal-session",
        expiresAt=datetime.now(UTC) + timedelta(minutes=5),
        active=True,
        emailVerified=True,
        passwordVerifiedAt=None,
        mfaVerifiedAt=None,
    )

    async def check_session() -> None:
        async with AsyncClient(
            transport=ASGITransport(app=create_app()), base_url="http://testserver"
        ) as client:
            url = "/api/v1/session"
            identity_headers = {"X-User-Id": "forged-account", "X-Role": "owner"}
            assert (await client.get(url, headers=identity_headers)).status_code == 401
            assert (
                await client.get(url, headers={"Cookie": "unrelated=synthetic"})
            ).status_code == 401
            validate.assert_not_called()

            cookie = "__Host-program-session=opaque"
            headers = {**identity_headers, "Cookie": "unrelated=value; " + cookie}
            cross_origin = {**headers, "Origin": "https://different.example.test"}
            assert (await client.get(url, headers=cross_origin)).status_code == 403
            validate.assert_not_called()

            validate.return_value = (503, None)
            assert (await client.get(url, headers=headers)).status_code == 503
            validate.assert_called_once_with("https://127.0.0.1:3000", "1" * 64, cookie)

            validate.return_value = (200, proof.model_copy(update={"active": False}))
            assert (await client.get(url, headers=headers)).status_code == 403
            validate.return_value = (
                200,
                proof.model_copy(update={"emailVerified": False}),
            )
            assert (await client.get(url, headers=headers)).status_code == 403

            validate.return_value = (200, proof)
            response = await client.get(url, headers=headers)
            assert response.status_code == 200
            assert response.headers["cache-control"] == "private, no-store"
            assert response.json() == {"accountId": "authorized-account"}

            workspace = "/api/v1/workspace"
            forged = {
                **headers,
                "X-MFA-Verified": "true",
                "X-Staff-Role": "owner",
            }
            assert (
                await client.get(workspace, headers=identity_headers)
            ).status_code == 401
            assert (
                await client.get(workspace, headers=cross_origin)
            ).status_code == 403
            response = await client.get(workspace, headers=forged)
            assert response.status_code == 200
            assert response.headers["cache-control"] == "private, no-store"
            assert response.json() == {"staffSecurity": False}

            now = datetime.now(UTC)
            validate.return_value = (
                200,
                proof.model_copy(update={"passwordVerifiedAt": now}),
            )
            assert (await client.get(workspace, headers=forged)).json() == {
                "staffSecurity": False
            }

            validate.return_value = (
                200,
                proof.model_copy(
                    update={"passwordVerifiedAt": now, "mfaVerifiedAt": now}
                ),
            )
            assert (await client.get(workspace, headers=headers)).json() == {
                "staffSecurity": True
            }
            validate.return_value = (401, None)
            assert (await client.get(workspace, headers=forged)).status_code == 401
            validate.return_value = (503, None)
            assert (await client.get(workspace, headers=forged)).status_code == 503

    asyncio.run(check_session())
