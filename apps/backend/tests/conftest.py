import os
import shlex
import subprocess
from collections.abc import Iterator
from pathlib import Path
from tempfile import TemporaryDirectory

import pytest
from sqlalchemy import URL, create_engine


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
