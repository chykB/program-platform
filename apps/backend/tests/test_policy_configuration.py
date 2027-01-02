from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest
from alembic import command
from alembic.config import Config
from pydantic import ValidationError
from sqlalchemy import URL, create_engine, text
from sqlalchemy.exc import DBAPIError, IntegrityError

from app.platform.policy_configuration import (
    PolicyVersion,
    PolicyVersionRef,
    find_policy_version,
)

POLICY_KEY = "engagement-passing-threshold"
PROPOSED_DATE = datetime(2030, 1, 1, tzinfo=UTC)


@pytest.mark.parametrize(
    "changes",
    [
        {"parameters": {"minimum_overall_score_percent": 69}},
        {"parameters": {"minimum_overall_score_percent": 71}},
        {"parameters": {"minimum_overall_score_percent": "70"}},
        {"parameters": {"minimum_overall_score_percent": 70.0}},
        {
            "parameters": {
                "minimum_overall_score_percent": 70,
                "skip_mandatory_criteria": True,
            }
        },
        {"schema_version": 2},
        {"schema_version": True},
        {"version": 0},
        {"proposed_effective_at": PROPOSED_DATE.replace(tzinfo=None)},
        {"applicability": "independent_assessment"},
        {"policy_key": "unregistered-policy"},
    ],
)
def test_policy_versions_require_approved_schema_and_values(
    changes: dict[str, object],
) -> None:
    with pytest.raises(ValidationError):
        PolicyVersion.model_validate(
            {
                "policy_key": POLICY_KEY,
                "version": 1,
                "schema_version": 1,
                "applicability": "engagement_assessment",
                "proposed_effective_at": PROPOSED_DATE,
                "parameters": {"minimum_overall_score_percent": 70},
                **changes,
            }
        )


def test_private_policy_catalog_preserves_exact_versions_and_denies_runtime_access(
    postgres_urls: tuple[URL, URL, URL], monkeypatch: pytest.MonkeyPatch
) -> None:
    app_url, migration_url, _ = postgres_urls
    monkeypatch.setenv("PROGRAM_PLATFORM_ENVIRONMENT", "test")
    monkeypatch.setenv("PROGRAM_PLATFORM_DATABASE_URL", app_url.render_as_string())
    monkeypatch.setenv(
        "PROGRAM_PLATFORM_MIGRATION_DATABASE_URL", migration_url.render_as_string()
    )
    migration = Config(str(Path(__file__).resolve().parents[1] / "alembic.ini"))
    command.upgrade(migration, "0008")
    store = create_engine(migration_url)
    runtime = create_engine(app_url)
    first = PolicyVersionRef(policy_key=POLICY_KEY, version=1)
    second = PolicyVersionRef(policy_key=POLICY_KEY, version=2)

    # Only the isolated migration owner writes these synthetic version records.
    insert = text("""
        INSERT INTO policy_configuration.version (
            policy_key, version, schema_version, applicability, proposed_effective_at, parameters
        ) VALUES (
            :key, :number, :schema, 'engagement_assessment', :date,
            '{"minimum_overall_score_percent": 70}'::jsonb
        )
    """)
    first_values = {"key": POLICY_KEY, "number": 1, "schema": 1, "date": PROPOSED_DATE}
    second_date = PROPOSED_DATE + timedelta(days=1)
    try:
        with store.begin() as connection:
            assert find_policy_version(connection, first) is None
            connection.execute(insert, first_values)
            originally_read = find_policy_version(connection, first)
            assert originally_read is not None
            assert originally_read.parameters.minimum_overall_score_percent == 70
            assert originally_read.proposed_effective_at == PROPOSED_DATE
            connection.execute(
                insert, {**first_values, "number": 2, "date": second_date}
            )
            assert find_policy_version(connection, first) == originally_read
            second_record = find_policy_version(connection, second)
            assert (
                second_record is not None
                and second_record.proposed_effective_at == second_date
            )
            assert (
                find_policy_version(
                    connection, PolicyVersionRef(policy_key=POLICY_KEY, version=3)
                )
                is None
            )
            with pytest.raises(IntegrityError), connection.begin_nested():
                connection.execute(insert, first_values)

        for statement in (
            "UPDATE policy_configuration.version SET applicability='changed'",
            "DELETE FROM policy_configuration.version",
            "TRUNCATE policy_configuration.version",
        ):
            with (
                pytest.raises(
                    DBAPIError, match="Policy configuration versions are immutable"
                ),
                store.begin() as connection,
            ):
                connection.exec_driver_sql(statement)

        with (
            pytest.raises(
                DBAPIError, match="permission denied for schema policy_configuration"
            ),
            runtime.connect() as connection,
        ):
            find_policy_version(connection, first)
        with (
            pytest.raises(
                DBAPIError, match="permission denied for schema policy_configuration"
            ),
            runtime.begin() as connection,
        ):
            connection.execute(insert, {**first_values, "number": 3})

        with store.begin() as connection:
            connection.execute(insert, {**first_values, "number": 4, "schema": 2})
            with pytest.raises(ValidationError):
                find_policy_version(
                    connection, PolicyVersionRef(policy_key=POLICY_KEY, version=4)
                )
        with pytest.raises(DBAPIError, match="Policy configuration history requires"):
            command.downgrade(migration, "0007")
        with store.connect() as connection:
            assert find_policy_version(connection, first) == originally_read
            assert (
                connection.scalar(text("SELECT version_num FROM alembic_version"))
                == "0008"
            )
    finally:
        runtime.dispose()
        store.dispose()
