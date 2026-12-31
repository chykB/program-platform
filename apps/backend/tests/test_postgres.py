import asyncio
import os
import shlex
import subprocess
from collections.abc import Iterator
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock

import psycopg
import pytest
from alembic import command
from alembic.config import Config
from httpx import ASGITransport, AsyncClient
from sqlalchemy import URL, create_engine, text
from sqlalchemy.exc import OperationalError

from app.main import create_app


@pytest.fixture
def postgres_urls(
    monkeypatch: pytest.MonkeyPatch,
) -> Iterator[tuple[URL, URL, URL]]:
    pg_bin = Path(
        os.environ.get("PROGRAM_PLATFORM_TEST_PG_BIN", "/usr/lib/postgresql/16/bin")
    )
    initdb = pg_bin / "initdb"
    pg_ctl = pg_bin / "pg_ctl"
    if not initdb.is_file() or not pg_ctl.is_file():
        pytest.fail(
            "Set PROGRAM_PLATFORM_TEST_PG_BIN to the PostgreSQL server bin directory."
        )

    for name in list(os.environ):
        if name.startswith("PG"):
            monkeypatch.delenv(name)

    cluster = TemporaryDirectory(prefix="program-pg-", delete=False)
    cluster_path = Path(cluster.name)
    data = cluster_path / "data"
    socket = cluster_path / "socket"
    try:
        socket.mkdir(mode=0o700)
        subprocess.run(
            [
                initdb,
                "-D",
                data,
                "--username=bootstrap",
                "--auth-local=trust",
                "--auth-host=reject",
                "--no-sync",
            ],
            check=True,
            timeout=45,
        )
        # The private socket and disabled TCP keep this cluster isolated.
        subprocess.run(
            [
                pg_ctl,
                "-D",
                data,
                "-l",
                cluster_path / "postgres.log",
                "-o",
                f"-c listen_addresses='' -k {shlex.quote(str(socket))}",
                "-w",
                "start",
            ],
            check=True,
            timeout=35,
        )
        admin_url = URL.create(
            "postgresql+psycopg",
            username="bootstrap",
            database="postgres",
            query={"host": str(socket), "port": "5432"},
        )
        admin = create_engine(admin_url, isolation_level="AUTOCOMMIT")
        try:
            with admin.connect() as connection:
                connection.exec_driver_sql("CREATE ROLE test_migrator LOGIN")
                connection.exec_driver_sql("CREATE ROLE test_app LOGIN")
                connection.exec_driver_sql(
                    "CREATE DATABASE program_platform_test OWNER test_migrator"
                )
                connection.exec_driver_sql("CREATE DATABASE sibling")
                connection.exec_driver_sql(
                    "REVOKE CONNECT ON DATABASE sibling FROM PUBLIC"
                )
                connection.exec_driver_sql(
                    "REVOKE CONNECT ON DATABASE program_platform_test FROM PUBLIC"
                )
                connection.exec_driver_sql(
                    "GRANT CONNECT ON DATABASE program_platform_test TO test_app"
                )
        finally:
            admin.dispose()
        yield (
            admin_url.set(username="test_app", database="program_platform_test"),
            admin_url.set(username="test_migrator", database="program_platform_test"),
            admin_url.set(database="sibling"),
        )
    finally:
        if (data / "postmaster.pid").exists():
            subprocess.run(
                [pg_ctl, "-D", data, "-m", "fast", "-t", "20", "-w", "stop"],
                check=True,
                timeout=30,
            )
        cluster.cleanup()


def test_postgresql_connectivity_migrations_and_database_isolation(
    postgres_urls: tuple[URL, URL, URL], monkeypatch: pytest.MonkeyPatch
) -> None:
    app_url, migration_url, sibling_url = postgres_urls
    monkeypatch.setenv("PROGRAM_PLATFORM_ENVIRONMENT", "test")
    monkeypatch.setenv("PROGRAM_PLATFORM_DATABASE_URL", app_url.render_as_string())
    monkeypatch.setenv(
        "PROGRAM_PLATFORM_MIGRATION_DATABASE_URL", migration_url.render_as_string()
    )

    connect = Mock(wraps=psycopg.connect)
    monkeypatch.setattr(psycopg, "connect", connect)

    migration = create_engine(migration_url)
    sibling = create_engine(sibling_url)
    denied = create_engine(app_url.set(database="sibling"))
    alembic = Config(str(Path(__file__).resolve().parents[1] / "alembic.ini"))
    try:
        with migration.begin() as connection:
            connection.exec_driver_sql("CREATE TABLE synthetic_probe (value integer)")
            connection.exec_driver_sql("INSERT INTO synthetic_probe VALUES (42)")
        command.upgrade(alembic, "head")
        assert connect.call_args_list[-1].kwargs["connect_timeout"] == 30
        assert connect.call_args_list[-1].kwargs["user"] == "test_migrator"
        with migration.connect() as connection:
            assert (
                connection.scalar(text("SELECT version_num FROM alembic_version"))
                == "0002"
            )
            assert connection.scalar(text("SELECT value FROM synthetic_probe")) == 42

        with sibling.connect() as connection:
            assert (
                connection.scalar(text("SELECT to_regclass('public.alembic_version')"))
                is None
            )
        with pytest.raises(OperationalError), denied.connect():
            pytest.fail(
                "The application role unexpectedly connected to the sibling database."
            )

        async def check_database_readiness() -> None:
            app = create_app()
            async with (
                app.router.lifespan_context(app),
                AsyncClient(
                    transport=ASGITransport(app=app), base_url="http://testserver"
                ) as client,
            ):
                response = await client.get("/health/ready")
                assert response.status_code == 200
                assert response.json() == {"status": "ready"}
                assert connect.call_args_list[-1].kwargs["connect_timeout"] == 3
                assert connect.call_args_list[-1].kwargs["user"] == "test_app"

            monkeypatch.setenv(
                "PROGRAM_PLATFORM_DATABASE_URL",
                app_url.set(database="sibling").render_as_string(),
            )
            app = create_app()
            async with (
                app.router.lifespan_context(app),
                AsyncClient(
                    transport=ASGITransport(app=app), base_url="http://testserver"
                ) as client,
            ):
                assert (await client.get("/health/live")).status_code == 200
                assert (await client.get("/health/ready")).status_code == 503

        asyncio.run(check_database_readiness())

        command.downgrade(alembic, "base")
        assert connect.call_args_list[-1].kwargs["connect_timeout"] == 30
        with migration.connect() as connection:
            assert connection.scalar(text("SELECT count(*) FROM alembic_version")) == 0
            assert connection.scalar(text("SELECT value FROM synthetic_probe")) == 42
    finally:
        denied.dispose()
        sibling.dispose()
        migration.dispose()
