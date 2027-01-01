import asyncio
import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from uuid import UUID, uuid4

import pytest
from fastapi import FastAPI, HTTPException
from httpx import ASGITransport, AsyncClient
from pydantic import BaseModel, ConfigDict, ValidationError

from app.api import export_types
from app.api.contracts import (
    OperationAccepted,
    OperationStatus,
    PageInfo,
    PageParameters,
)
from app.main import create_app
from app.platform.settings import Settings


def local_app() -> FastAPI:
    return create_app(
        Settings.model_validate(
            {
                "environment": "test",
                "database_url": "postgresql+psycopg://probe@127.0.0.1:1/program_platform_unit",
                "web_origin": "https://127.0.0.1:3000",
                "auth_service_secret": "1" * 64,
            }
        )
    )


@asynccontextmanager
async def local_client(app: FastAPI) -> AsyncIterator[AsyncClient]:
    async with (
        app.router.lifespan_context(app),
        AsyncClient(
            transport=ASGITransport(app=app), base_url="http://testserver"
        ) as client,
    ):
        yield client


def test_pagination_defaults_bounds_and_safe_request_validation() -> None:
    app = local_app()

    class ProbeInput(BaseModel):
        model_config = ConfigDict(extra="forbid")
        count: int

    @app.get("/probe")
    def paginate(page: PageParameters) -> dict[str, object]:
        return {**page.model_dump(), **PageInfo(next_cursor=None).model_dump()}

    @app.post("/probe")
    def post(body: ProbeInput) -> ProbeInput:
        return body

    async def check() -> None:
        async with local_client(app) as client:
            defaults = await client.get(
                "/probe", headers={"X-Correlation-ID": "caller-controlled"}
            )
            assert defaults.status_code == 200
            assert defaults.json() == {"limit": 25, "cursor": None, "next_cursor": None}
            assert UUID(defaults.headers["x-correlation-id"]).version == 4
            bounded = await client.get(
                "/probe", params={"limit": 100, "cursor": "opaque_X-y"}
            )
            assert bounded.json() == {
                "limit": 100,
                "cursor": "opaque_X-y",
                "next_cursor": None,
            }
            assert (
                bounded.headers["x-correlation-id"]
                != defaults.headers["x-correlation-id"]
            )

            cases = [
                ("limit=0", "out_of_bounds"),
                ("limit=101", "out_of_bounds"),
                ("cursor=private.example", "invalid"),
                ("cursor=" + "x" * 513, "out_of_bounds"),
                ("private-example=private-value", "unknown_field"),
            ]
            for query, code in cases:
                response = await client.get("/probe?" + query)
                assert response.status_code == 422
                assert response.headers["content-type"] == "application/problem+json"
                assert response.json()["errors"] == [{"source": "query", "code": code}]
                assert (
                    response.json()["correlation_id"]
                    == response.headers["x-correlation-id"]
                )
                assert "private" not in response.text

            invalid = await client.post("/probe", json={"count": "synthetic-secret"})
            assert invalid.status_code == 422
            assert invalid.json()["errors"] == [{"source": "body", "code": "invalid"}]
            assert "synthetic-secret" not in invalid.text
            assert (await client.post("/probe", json={"count": 2})).json() == {
                "count": 2
            }
            responses = (await client.get("/openapi.json")).json()["paths"]["/probe"][
                "post"
            ]["responses"]
            assert set(responses["422"]["content"]) == {"application/problem+json"}
            assert responses["422"]["headers"]["X-Correlation-ID"]["required"]

    asyncio.run(check())


def test_errors_keep_status_recovery_headers_and_safe_diagnostics(
    caplog: pytest.LogCaptureFixture,
) -> None:
    app = local_app()

    @app.get("/probe/{status}")
    def fail(status: int) -> None:
        if status == 500:
            raise RuntimeError("synthetic-log-secret")
        raise HTTPException(
            status,
            detail="synthetic-error-secret",
            headers={"Retry-After": "60", "X-Untrusted": "synthetic-header-secret"},
        )

    async def check() -> None:
        with caplog.at_level(logging.ERROR, logger="app.api.boundary"):
            async with local_client(app) as client:
                for status in (400, 401, 403, 409, 429, 500, 503):
                    response = await client.get(f"/probe/{status}")
                    assert response.status_code == status
                    assert (
                        response.headers["content-type"] == "application/problem+json"
                    )
                    assert response.headers["cache-control"] == "private, no-store"
                    assert response.json()["status"] == status
                    assert (
                        response.headers["x-correlation-id"]
                        == response.json()["correlation_id"]
                    )
                    assert "synthetic" not in response.text
                    assert "x-untrusted" not in response.headers
                    if status == 429:
                        assert response.headers["retry-after"] == "60"
                    if status == 500:
                        assert response.headers["x-correlation-id"] in caplog.text
                assert "synthetic-log-secret" not in caplog.text
                assert "GET" in (await client.put("/probe/403")).headers["allow"]

    asyncio.run(check())


def test_async_openapi_describes_contracts_without_registering_routes() -> None:
    operation_id = uuid4()
    acceptance = OperationAccepted(operation_id=operation_id)
    assert acceptance.status_url == f"/api/v1/operations/{operation_id}"
    status = OperationStatus(
        operation_id=operation_id,
        state="waiting",
        cancellation_requested=True,
        reason_code="reconciliation_required",
    )
    assert status.state == "waiting"
    with pytest.raises(
        ValidationError, match="Uncertain effects must await reconciliation"
    ):
        OperationStatus.model_validate({**status.model_dump(), "state": "succeeded"})

    async def check() -> None:
        async with local_client(local_app()) as client:
            schema = (await client.get("/openapi.json")).json()
            planned = schema["x-async-operation-contracts"]
            assert (
                planned["acceptance"]["status"]
                == planned["cancellation"]["status"]
                == 202
            )
            assert planned["polling"]["errors"] == [401, 404, 422]
            assert planned["cancellation"]["idempotencyHeader"] == "Idempotency-Key"
            assert planned["polling"]["path"] not in schema["paths"]
            assert planned["cancellation"]["path"] not in schema["paths"]
            assert (await client.get(acceptance.status_url)).status_code == 404
            assert (
                await client.post(acceptance.status_url + "/cancel")
            ).status_code == 404
            session = schema["paths"]["/api/v1/session"]["get"]
            assert session["security"] == [{"LocalSession": []}]
            assert (
                schema["components"]["securitySchemes"]["LocalSession"]["in"]
                == "cookie"
            )

    asyncio.run(check())


def test_codegen_detects_stale_types_without_writing(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    class StaleOutput:
        def is_file(self) -> bool:
            return True

        def read_bytes(self) -> bytes:
            return b"stale types"

    monkeypatch.setattr(export_types, "OUTPUT", StaleOutput())
    monkeypatch.setattr("sys.argv", ["export_types", "--check"])
    with pytest.raises(SystemExit, match="Frontend API types are stale"):
        export_types.main()
