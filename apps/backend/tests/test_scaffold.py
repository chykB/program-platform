import asyncio
from uuid import UUID

import pytest
from httpx import ASGITransport, AsyncClient
from pydantic import ValidationError

from app.api import health
from app.main import create_app
from app.platform.settings import MigrationSettings


@pytest.mark.parametrize(
    ("value", "error_type"),
    [(None, "missing"), ("unsupported-environment", "literal_error")],
)
def test_app_requires_a_valid_environment(
    monkeypatch: pytest.MonkeyPatch, value: str | None, error_type: str
) -> None:
    set_unit_database_url(monkeypatch)
    if value is None:
        monkeypatch.delenv("PROGRAM_PLATFORM_ENVIRONMENT", raising=False)
    else:
        monkeypatch.setenv("PROGRAM_PLATFORM_ENVIRONMENT", value)

    with pytest.raises(ValidationError) as error:
        create_app()

    errors = error.value.errors(include_input=False)
    assert [(item["loc"], item["type"]) for item in errors] == [
        (("environment",), error_type)
    ]
    if value is not None:
        assert value not in str(error.value)


def test_health_probes_follow_application_lifespan(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("PROGRAM_PLATFORM_ENVIRONMENT", "test")
    set_unit_database_url(monkeypatch)
    monkeypatch.setattr(health, "database_is_ready", lambda engine: True)
    app = create_app()

    async def check_probes() -> None:
        # ASGITransport leaves startup and shutdown under the test's control.
        async with AsyncClient(
            transport=ASGITransport(app=app), base_url="http://testserver"
        ) as client:
            response = await client.get("/health/live")
            assert response.status_code == 200
            assert response.json() == {"status": "live"}

            response = await client.get("/health/ready")
            assert response.status_code == 503
            assert response.headers["content-type"] == "application/problem+json"
            assert response.headers["cache-control"] == "no-store"
            problem = response.json()
            assert problem["status"] == 503
            assert problem["title"] == "Service Unavailable"
            assert response.headers["x-correlation-id"] == problem["correlation_id"]
            assert UUID(problem["correlation_id"]).version == 4

            async with app.router.lifespan_context(app):
                response = await client.get("/health/ready")
                assert response.status_code == 200
                assert response.headers["cache-control"] == "no-store"
                assert response.json() == {"status": "ready"}

            response = await client.get("/health/ready")
            assert response.status_code == 503

    asyncio.run(check_probes())


@pytest.mark.parametrize(
    ("environment", "expected_status"),
    [
        ("development", 200),
        ("test", 200),
        ("staging", 404),
        ("production", 404),
    ],
)
def test_openapi_is_available_in_local_environments(
    monkeypatch: pytest.MonkeyPatch, environment: str, expected_status: int
) -> None:
    monkeypatch.setenv("PROGRAM_PLATFORM_ENVIRONMENT", environment)
    set_unit_database_url(monkeypatch)
    app = create_app()

    async def check_openapi() -> None:
        async with AsyncClient(
            transport=ASGITransport(app=app), base_url="http://testserver"
        ) as client:
            response = await client.get("/openapi.json")
            assert response.status_code == expected_status
            if expected_status == 200:
                paths = response.json()["paths"]
                assert set(paths) == {"/health/live", "/health/ready"}
                error_content = paths["/health/ready"]["get"]["responses"]["503"][
                    "content"
                ]
                assert set(error_content) == {"application/problem+json"}

    asyncio.run(check_openapi())


def set_unit_database_url(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv(
        "PROGRAM_PLATFORM_DATABASE_URL",
        "postgresql+psycopg://probe@127.0.0.1:1/program_platform_unit",
    )


@pytest.mark.parametrize(
    ("value", "error_type"),
    [(None, "missing"), ("sqlite:///invalid-marker", "value_error")],
)
def test_app_rejects_missing_or_unsafe_database_urls(
    monkeypatch: pytest.MonkeyPatch, value: str | None, error_type: str
) -> None:
    monkeypatch.setenv("PROGRAM_PLATFORM_ENVIRONMENT", "test")
    if value is None:
        monkeypatch.delenv("PROGRAM_PLATFORM_DATABASE_URL", raising=False)
    else:
        monkeypatch.setenv("PROGRAM_PLATFORM_DATABASE_URL", value)

    with pytest.raises(ValidationError) as error:
        create_app()

    errors = error.value.errors(include_input=False)
    assert [(item["loc"], item["type"]) for item in errors] == [
        (("database_url",), error_type)
    ]
    assert "invalid-marker" not in str(error.value)


def test_migrations_require_their_own_database_setting(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    set_unit_database_url(monkeypatch)
    monkeypatch.delenv("PROGRAM_PLATFORM_MIGRATION_DATABASE_URL", raising=False)

    with pytest.raises(ValidationError) as error:
        MigrationSettings.model_validate({})

    errors = error.value.errors(include_input=False)
    assert [(item["loc"], item["type"]) for item in errors] == [
        (("migration_database_url",), "missing")
    ]
