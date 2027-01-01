from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime, timedelta
from pathlib import Path
from uuid import UUID, uuid4

import pytest
from alembic import command
from alembic.config import Config
from sqlalchemy import URL, create_engine, text
from sqlalchemy.exc import DBAPIError, SQLAlchemyError

from app.api.session import VerifiedSession
from app.authorization import OWNER, AuthorizationDenied, StaffAssignments

ORG = "program"
OWNER_ID = "owner"
STAFF = "staff"
OTHER = "other"
ROLE = "content_author"
SCOPE = "curriculum:draft:one"
SECOND_SCOPE = "curriculum:draft:two"
HIGH_SCOPE = "curriculum:publication:one"
REASON = "Synthetic authorization verification"
PROOF_AT = datetime.now(UTC)


def migration_config() -> Config:
    return Config(str(Path(__file__).resolve().parents[1] / "alembic.ini"))


@pytest.fixture
def assignments(
    postgres_urls: tuple[URL, URL, URL], monkeypatch: pytest.MonkeyPatch
) -> Iterator[StaffAssignments]:
    app_url, migration_url, _ = postgres_urls
    monkeypatch.setenv("PROGRAM_PLATFORM_ENVIRONMENT", "test")
    monkeypatch.setenv("PROGRAM_PLATFORM_DATABASE_URL", app_url.render_as_string())
    monkeypatch.setenv(
        "PROGRAM_PLATFORM_MIGRATION_DATABASE_URL", migration_url.render_as_string()
    )
    command.upgrade(migration_config(), "head")
    engine = create_engine(migration_url)
    try:
        with engine.begin() as connection:
            connection.execute(
                text("""
                    INSERT INTO auth."user" (id, name, email, "emailVerified")
                    VALUES (:id, :id, :email, true)
                """),
                [
                    {"id": account, "email": f"{account}@example.test"}
                    for account in (OWNER_ID, STAFF, OTHER)
                ],
            )
            connection.execute(
                text("""
                    INSERT INTO auth.session (id, token, "expiresAt", "updatedAt", "userId",
                        staff_password_at, staff_mfa_at, staff_security_version)
                    VALUES (:id, :token, now() + interval '2 hours', now(), :account, :checked, :checked, 0)
                """),
                [
                    {
                        "id": f"{account}-session",
                        "token": f"synthetic-token-{account}",
                        "account": account,
                        "checked": PROOF_AT,
                    }
                    for account in (OWNER_ID, STAFF, OTHER)
                ],
            )
            connection.exec_driver_sql("""
                INSERT INTO auth.staff_factor (account_id, secret, recovery_codes, verified)
                SELECT id, 'synthetic-factor', 'synthetic-recovery', true FROM auth."user"
            """)
            connection.exec_driver_sql("""
                INSERT INTO staff_authorization.organization
                    (id, initial_owner_id, bootstrap_authorization_ref,
                     bootstrap_operator_id, bootstrap_ready)
                VALUES ('program', 'owner', 'synthetic-approval', 'operator', true),
                       ('unrelated', 'other', 'unrelated-approval', 'operator', false)
            """)
            connection.exec_driver_sql("""
                INSERT INTO staff_authorization.membership (organization_id, account_id)
                VALUES ('program', 'owner'), ('program', 'staff'),
                    ('unrelated', 'other')
            """)
            connection.execute(
                text("""
                    INSERT INTO staff_authorization.scope_policy
                        (organization_id, role, scope, policy_version, classification,
                         active, operations)
                    VALUES ('program', :role, :scope, 'v1', :classification,
                        true, ARRAY['read'])
                """),
                [
                    {"role": ROLE, "scope": SCOPE, "classification": "ordinary"},
                    {"role": ROLE, "scope": SECOND_SCOPE, "classification": "ordinary"},
                    {
                        "role": ROLE,
                        "scope": HIGH_SCOPE,
                        "classification": "high_privilege",
                    },
                    {
                        "role": "technical_administrator",
                        "scope": SCOPE,
                        "classification": "high_privilege",
                    },
                ],
            )
        yield StaffAssignments(engine)
    finally:
        engine.dispose()


def session(account: str) -> VerifiedSession:
    now = datetime.now(UTC)
    return VerifiedSession(
        accountId=account,
        sessionId=f"{account}-session",
        active=True,
        emailVerified=True,
        expiresAt=now + timedelta(hours=2),
        passwordVerifiedAt=PROOF_AT,
        mfaVerifiedAt=PROOF_AT,
    )


def bootstrap(assignments: StaffAssignments, *, operator: str = "operator") -> UUID:
    return assignments.bootstrap_owner(
        ORG,
        OWNER_ID,
        operator_id=operator,
        authorization_ref="synthetic-approval",
        correlation_id=uuid4(),
    )


def request(
    assignments: StaffAssignments,
    *,
    scope: str = SCOPE,
    role: str = ROLE,
    target: str = STAFF,
    actor: VerifiedSession | None = None,
) -> UUID:
    return assignments.request_grant(
        ORG,
        actor if actor is not None else session(OWNER_ID),
        target,
        role,
        scope,
        reason=REASON,
        correlation_id=uuid4(),
    )


def approve(assignments: StaffAssignments, request_id: UUID, *, confirm=True) -> None:
    assignments.decide_grant(
        ORG,
        session(OWNER_ID),
        request_id,
        version=1,
        approve=True,
        confirmed=confirm,
        reason=REASON,
        correlation_id=uuid4(),
    )


def execute(assignments: StaffAssignments, request_id: UUID, *, version=2) -> UUID:
    return assignments.execute_grant(
        ORG,
        session(OWNER_ID),
        request_id,
        version=version,
        confirmed=True,
        reason=REASON,
        correlation_id=uuid4(),
    )


def check(
    assignments: StaffAssignments,
    actor: VerifiedSession,
    *,
    organization: str = ORG,
    role: str = ROLE,
    scope: str = SCOPE,
    operation: str = "read",
) -> UUID:
    with assignments.engine.begin() as connection:
        return assignments.require_scoped_operation(
            connection, organization, actor, role=role, scope=scope, operation=operation
        )


def test_bootstrap_requires_recorded_operator_and_can_run_only_once(
    assignments: StaffAssignments,
) -> None:
    with pytest.raises(AuthorizationDenied, match="owner_assignment_required"):
        request(assignments)
    with pytest.raises(AuthorizationDenied, match="bootstrap_authorization_mismatch"):
        bootstrap(assignments, operator="unapproved")
    with pytest.raises(AuthorizationDenied, match="bootstrap_authorization_mismatch"):
        assignments.bootstrap_owner(
            "unrelated",
            OTHER,
            operator_id="operator",
            authorization_ref="unrelated-approval",
            correlation_id=uuid4(),
        )

    with ThreadPoolExecutor(max_workers=2) as executor:
        attempts = [executor.submit(bootstrap, assignments) for _ in range(2)]
    rejected = [future.exception() for future in attempts if future.exception()]
    assert len(rejected) == 1
    assert isinstance(rejected[0], AuthorizationDenied)
    assert str(rejected[0]) == "bootstrap_already_consumed"

    owner = assignments.list_assignments(ORG, session(OWNER_ID), correlation_id=uuid4())
    assert [
        (entry["account_id"], entry["role"], entry["scope"]) for entry in owner
    ] == [(OWNER_ID, OWNER, "organization:program")]
    with pytest.raises(AuthorizationDenied):
        assignments.list_assignments(
            "unrelated", session(OWNER_ID), correlation_id=uuid4()
        )
    with pytest.raises(
        DBAPIError, match="Staff factor history requires an approved recovery procedure"
    ):
        command.downgrade(migration_config(), "0004")
    with assignments.engine.connect() as connection:
        assert (
            connection.scalar(text("SELECT version_num FROM alembic_version")) == "0005"
        )
    with assignments.engine.begin() as connection:
        connection.exec_driver_sql("DELETE FROM auth.staff_factor")
        connection.exec_driver_sql("""
            UPDATE auth.session SET staff_password_at=NULL, staff_mfa_at=NULL,
                staff_security_version=NULL
        """)
    command.downgrade(migration_config(), "0004")
    with pytest.raises(
        DBAPIError,
        match="Authorization history requires an approved recovery procedure",
    ):
        command.downgrade(migration_config(), "0003")
    with assignments.engine.connect() as connection:
        assert (
            connection.scalar(text("SELECT version_num FROM alembic_version")) == "0004"
        )


def test_grant_execution_and_revocation_are_exact_and_immediate(
    assignments: StaffAssignments,
) -> None:
    bootstrap(assignments)
    staff = session(STAFF)
    grant_id = request(assignments)
    with pytest.raises(AuthorizationDenied, match="duplicate_grant"):
        request(assignments)
    with pytest.raises(
        AuthorizationDenied, match="stale_or_expired_approval|grant_authority_changed"
    ):
        execute(assignments, grant_id)
    with pytest.raises(AuthorizationDenied, match="confirmation_or_reason_missing"):
        approve(assignments, grant_id, confirm=False)
    approve(assignments, grant_id)

    with pytest.raises(AuthorizationDenied, match="operation_outside_assignment"):
        check(assignments, staff)
    with pytest.raises(AuthorizationDenied, match="stale_or_expired_approval"):
        execute(assignments, grant_id, version=1)
    with ThreadPoolExecutor(max_workers=2) as executor:
        first = executor.submit(execute, assignments, grant_id)
        second = executor.submit(execute, assignments, grant_id)
        assignment = first.result()
        assert second.result() == assignment
    assert check(assignments, staff) == assignment

    with pytest.raises(AuthorizationDenied):
        check(assignments, staff, scope=SECOND_SCOPE)
    with pytest.raises(AuthorizationDenied):
        check(assignments, staff, operation="approve")
    with pytest.raises(AuthorizationDenied):
        check(assignments, staff, role="assessor")
    with pytest.raises(AuthorizationDenied):
        check(assignments, staff, organization="unrelated")
    with pytest.raises(AuthorizationDenied):
        check(assignments, session(OWNER_ID))
    with pytest.raises(AuthorizationDenied):
        check(assignments, session(OTHER).model_copy(update={"accountId": STAFF}))

    second_request = request(assignments, scope=SECOND_SCOPE)
    approve(assignments, second_request)
    second_assignment = execute(assignments, second_request)

    for target, version in ((OTHER, 1), (STAFF, 2)):
        with pytest.raises(AuthorizationDenied):
            assignments.revoke(
                ORG,
                session(OWNER_ID),
                assignment,
                target=target,
                version=version,
                confirmed=True,
                reason=REASON,
                correlation_id=uuid4(),
            )
    correlation_id = uuid4()
    assignments.revoke(
        ORG,
        session(OWNER_ID),
        assignment,
        target=STAFF,
        version=1,
        confirmed=True,
        reason=REASON,
        correlation_id=correlation_id,
    )
    with pytest.raises(AuthorizationDenied, match="operation_outside_assignment"):
        check(assignments, staff)
    assert execute(assignments, grant_id) == assignment
    with pytest.raises(AuthorizationDenied, match="operation_outside_assignment"):
        check(assignments, staff)
    assert check(assignments, staff, scope=SECOND_SCOPE) == second_assignment

    with assignments.engine.connect() as connection:
        details = connection.scalar(
            text("""
                SELECT details FROM staff_authorization.audit_event
                WHERE operation='revoke_assignment' AND outcome='allowed'
            """)
        )
        assert details["correlation_id"] == str(correlation_id)
        assert details["assignment_id"] == str(assignment)
        assert details["target"] == STAFF
        assert details["to_state"] == "revoked"
        assert (
            connection.scalar(
                text("""
                SELECT count(*) FROM staff_authorization.audit_event
                WHERE operation='revoke_assignment' AND outcome='denied'
            """)
            )
            == 2
        )


def test_disabled_grants_and_missing_staff_assurance(
    assignments: StaffAssignments,
    postgres_urls: tuple[URL, URL, URL],
) -> None:
    bootstrap(assignments)
    for target, role, scope in (
        (OWNER_ID, ROLE, SCOPE),
        (OTHER, ROLE, SCOPE),
        (STAFF, ROLE, "curriculum:draft:*"),
        (STAFF, ROLE, "curriculum:draft:unknown"),
        (STAFF, ROLE, HIGH_SCOPE),
        (STAFF, "technical_administrator", SCOPE),
        (STAFF, "academic_administrator", SCOPE),
        (STAFF, OWNER, SCOPE),
    ):
        with pytest.raises(AuthorizationDenied):
            request(assignments, target=target, role=role, scope=scope)
    with pytest.raises(AuthorizationDenied, match="owner_assignment_required"):
        request(assignments, actor=session(STAFF))
    with pytest.raises(AuthorizationDenied, match="privileged_session_required"):
        request(
            assignments,
            actor=session(OWNER_ID).model_copy(update={"mfaVerifiedAt": None}),
        )
    with pytest.raises(AuthorizationDenied, match="fresh_assurance_required"):
        request(
            assignments,
            actor=session(OWNER_ID).model_copy(
                update={"passwordVerifiedAt": datetime.now(UTC) - timedelta(minutes=11)}
            ),
        )

    app_engine = create_engine(postgres_urls[0])
    try:
        with (
            app_engine.begin() as connection,
            pytest.raises(DBAPIError, match="permission denied"),
        ):
            connection.exec_driver_sql("SELECT id FROM staff_authorization.assignment")
    finally:
        app_engine.dispose()


def test_approval_expires_and_invalidates_after_target_or_policy_changes(
    assignments: StaffAssignments,
) -> None:
    bootstrap(assignments)
    grant_id = request(assignments)
    approve(assignments, grant_id)
    with assignments.engine.begin() as connection:
        window = connection.scalar(
            text("""
            SELECT approval_expires_at - occurred_at
            FROM staff_authorization.grant_request
            CROSS JOIN staff_authorization.audit_event
            WHERE grant_request.id=:id AND operation='approve_grant' AND outcome='allowed'
        """),
            {"id": grant_id},
        )
        assert timedelta(hours=23, minutes=59) < window <= timedelta(hours=24)
        connection.execute(
            text("""
            UPDATE staff_authorization.grant_request SET approval_expires_at=now() - interval '1 second'
            WHERE id=:id
        """),
            {"id": grant_id},
        )
    with pytest.raises(AuthorizationDenied, match="stale_or_expired_approval"):
        execute(assignments, grant_id)

    assignments.cancel_grant(
        ORG,
        session(OWNER_ID),
        grant_id,
        version=2,
        confirmed=True,
        reason=REASON,
        correlation_id=uuid4(),
    )
    grant_id = request(assignments)
    approve(assignments, grant_id)
    with assignments.engine.begin() as connection:
        connection.exec_driver_sql("""
            UPDATE staff_authorization.scope_policy SET policy_version='v2'
            WHERE role='content_author' AND scope='curriculum:draft:one'
        """)
    with pytest.raises(AuthorizationDenied, match="scope_policy_changed"):
        execute(assignments, grant_id)

    grant_id = request(assignments, scope=SECOND_SCOPE)
    approve(assignments, grant_id)
    with assignments.engine.begin() as connection:
        connection.exec_driver_sql(
            """UPDATE auth."user" SET active=false WHERE id='staff'"""
        )
    with pytest.raises(AuthorizationDenied, match="account_outside_active_membership"):
        execute(assignments, grant_id)
    with assignments.engine.begin() as connection:
        connection.exec_driver_sql(
            """UPDATE auth."user" SET active=true WHERE id='staff'"""
        )
    with pytest.raises(AuthorizationDenied, match="grant_target_changed"):
        execute(assignments, grant_id)


def test_failed_audit_rolls_back_authorized_effects_and_denials_remain_denials(
    assignments: StaffAssignments, monkeypatch: pytest.MonkeyPatch
) -> None:
    bootstrap(assignments)
    grant_id = request(assignments)
    approve(assignments, grant_id)

    def unavailable(*_args: object) -> None:
        raise SQLAlchemyError("Synthetic audit failure")

    with monkeypatch.context() as failed:
        failed.setattr(assignments, "_audit", unavailable)
        with pytest.raises(
            AuthorizationDenied, match="authorization_store_unavailable"
        ):
            execute(assignments, grant_id)
        with pytest.raises(AuthorizationDenied, match="self_grant_denied"):
            request(assignments, target=OWNER_ID)

    with pytest.raises(AuthorizationDenied, match="operation_outside_assignment"):
        check(assignments, session(STAFF))
    assignment = execute(assignments, grant_id)
    assert check(assignments, session(STAFF)) == assignment

    with assignments.engine.begin() as connection:
        connection.exec_driver_sql("DELETE FROM auth.session WHERE id='staff-session'")
    with pytest.raises(AuthorizationDenied, match="privileged_session_required"):
        check(assignments, session(STAFF))


def test_rejected_request_grants_no_authority(assignments: StaffAssignments) -> None:
    bootstrap(assignments)
    grant_id = request(assignments)
    assignments.decide_grant(
        ORG,
        session(OWNER_ID),
        grant_id,
        version=1,
        approve=False,
        confirmed=True,
        reason=REASON,
        correlation_id=uuid4(),
    )
    [decision] = assignments.list_grant_requests(
        ORG, session(OWNER_ID), correlation_id=uuid4()
    )
    assert decision["state"] == "rejected"
    assert decision["approval_expires_at"] is None
    with pytest.raises(AuthorizationDenied):
        execute(assignments, grant_id)
    assert request(assignments) != grant_id


def test_scoped_operation_serializes_with_revocation(
    assignments: StaffAssignments,
) -> None:
    bootstrap(assignments)
    grant_id = request(assignments)
    approve(assignments, grant_id)
    assignment = execute(assignments, grant_id)
    staff = session(STAFF)

    with assignments.engine.begin() as mutation:
        assert (
            assignments.require_scoped_operation(
                mutation, ORG, staff, role=ROLE, scope=SCOPE, operation="read"
            )
            == assignment
        )
        with assignments.engine.begin() as competing:
            with pytest.raises(DBAPIError, match="could not obtain lock"):
                competing.execute(
                    text("""
                        SELECT id FROM staff_authorization.organization WHERE id=:org
                        FOR UPDATE NOWAIT
                    """),
                    {"org": ORG},
                )
            competing.rollback()
    assignments.revoke(
        ORG,
        session(OWNER_ID),
        assignment,
        target=STAFF,
        version=1,
        confirmed=True,
        reason=REASON,
        correlation_id=uuid4(),
    )
    with pytest.raises(AuthorizationDenied, match="operation_outside_assignment"):
        check(assignments, staff)


def test_mutation_requires_current_persisted_password_and_mfa_proof(
    assignments: StaffAssignments,
) -> None:
    bootstrap(assignments)
    proof = session(OWNER_ID)
    corrected_by_caller = proof.model_copy(
        update={"passwordVerifiedAt": PROOF_AT - timedelta(seconds=1)}
    )
    with pytest.raises(AuthorizationDenied, match="session_assurance_mismatch"):
        request(assignments, actor=corrected_by_caller)

    stale = PROOF_AT - timedelta(minutes=11)
    with assignments.engine.begin() as connection:
        connection.execute(
            text("""
                UPDATE auth.session SET staff_password_at=:stale, staff_mfa_at=:stale
                WHERE id=:id
            """),
            {"stale": stale, "id": proof.sessionId},
        )
    historical = proof.model_copy(
        update={"passwordVerifiedAt": stale, "mfaVerifiedAt": stale}
    )
    assert assignments.list_assignments(ORG, historical, correlation_id=uuid4())
    with pytest.raises(AuthorizationDenied, match="fresh_assurance_required"):
        request(assignments, actor=historical)
    with assignments.engine.begin() as connection:
        connection.execute(
            text(
                'UPDATE auth."user" SET security_version=security_version+1 WHERE id=:id'
            ),
            {"id": proof.accountId},
        )
    with pytest.raises(AuthorizationDenied, match="privileged_session_required"):
        assignments.list_assignments(ORG, historical, correlation_id=uuid4())
