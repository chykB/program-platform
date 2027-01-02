from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime, timedelta
from uuid import UUID, uuid4

import pytest
from alembic import command
from pydantic import ValidationError
from sqlalchemy import URL, create_engine, text
from sqlalchemy.exc import DBAPIError
from test_authorization import (
    ORG,
    OTHER,
    OWNER_ID,
    STAFF,
    assignments,
    bootstrap,
    migration_config,
    session,
)

from app.authorization import AuthorizationDenied, StaffAssignments
from app.platform.policy_configuration import find_policy_version
from app.platform.threshold_workflow import (
    ADMIN,
    POLICY_KEY,
    REVIEWER,
    SCOPE,
    EngagementThresholdWorkflow,
    Stage,
    ThresholdProposal,
)


@pytest.fixture
def workflow(request: pytest.FixtureRequest) -> EngagementThresholdWorkflow:
    staff: StaffAssignments = request.getfixturevalue(assignments.__name__)
    owner_assignment = bootstrap(staff)
    with staff.engine.begin() as connection:
        connection.exec_driver_sql("""
            INSERT INTO staff_authorization.membership (organization_id, account_id)
            VALUES ('program', 'other')
        """)
        for role, account, classification, operations in (
            (ADMIN, STAFF, "high_privilege", ["propose", "activate", "restore"]),
            (REVIEWER, OTHER, "ordinary", ["academic_review"]),
        ):
            request_id = uuid4()
            values = {
                "org": ORG,
                "role": role,
                "account": account,
                "classification": classification,
                "operations": operations,
                "scope": SCOPE,
                "owner": OWNER_ID,
                "owner_assignment": owner_assignment,
                "request_id": request_id,
                "assignment": uuid4(),
            }
            connection.execute(
                text("""
                INSERT INTO staff_authorization.scope_policy
                    (organization_id, role, scope, policy_version, classification, active, operations)
                VALUES (:org, :role, :scope, 'v1', :classification, true, :operations)
            """),
                values,
            )
            # Synthetic, preauthorized test assignments. Real high-privilege granting remains disabled.
            connection.execute(
                text("""
                INSERT INTO staff_authorization.grant_request
                    (id, organization_id, account_id, role, scope, policy_version, requester_id,
                     owner_assignment_id, requester_security_version, target_security_version, state,
                     approver_id, approval_expires_at)
                VALUES (:request_id, :org, :account, :role, :scope, 'v1', :owner, :owner_assignment,
                    0, 0, 'executed', :owner, clock_timestamp() + interval '24 hours')
            """),
                values,
            )
            connection.execute(
                text("""
                INSERT INTO staff_authorization.assignment
                    (id, organization_id, account_id, role, scope, policy_version, request_id)
                VALUES (:assignment, :org, :account, :role, :scope, 'v1', :request_id)
            """),
                values,
            )
    return EngagementThresholdWorkflow(staff.engine)


@pytest.fixture
def clock(monkeypatch: pytest.MonkeyPatch) -> Callable[[timedelta], datetime]:
    now = datetime.now(UTC)

    def move(delta: timedelta = timedelta()) -> datetime:
        nonlocal now
        now += delta
        return now

    monkeypatch.setattr(
        EngagementThresholdWorkflow, "_now", staticmethod(lambda _connection: move())
    )
    return move


def proposal(
    version: int, effective_at: datetime, *, restore: bool = False
) -> ThresholdProposal:
    return ThresholdProposal(
        policy_key=POLICY_KEY,
        version=version,
        effective_at=effective_at,
        action="restore" if restore else "activate",
    )


def propose(workflow: EngagementThresholdWorkflow, change: ThresholdProposal) -> UUID:
    return workflow.propose(
        ORG, session(STAFF), change, confirmed=True, correlation_id=uuid4()
    )


def advance(
    workflow: EngagementThresholdWorkflow,
    change: UUID,
    stage: Stage,
    account: str | None = None,
) -> UUID:
    actor = (
        account
        or {"academic_review": OTHER, "owner_approval": OWNER_ID, "execution": STAFF}[
            stage
        ]
    )
    return workflow.advance(
        ORG, session(actor), change, stage, confirmed=True, correlation_id=uuid4()
    )


def approve(workflow: EngagementThresholdWorkflow, change: UUID) -> None:
    advance(workflow, change, "academic_review")
    advance(workflow, change, "owner_approval")


def test_prospective_activation_and_restoration_preserve_enrollment_pins(
    workflow: EngagementThresholdWorkflow,
    clock: Callable[[timedelta], datetime],
) -> None:
    hour = timedelta(hours=1)
    first = propose(workflow, proposal(1, clock(timedelta()) + hour))
    approve(workflow, first)
    assert advance(workflow, first, "execution") == first
    with workflow.staff.engine.begin() as connection:
        assert workflow.version_for_new_enrollment(connection, ORG) is None
        assert workflow.version_for_new_enrollment(connection, "unrelated") is None
    with pytest.raises(
        AuthorizationDenied, match="threshold_target_not_previously_effective"
    ):
        propose(workflow, proposal(3, clock(timedelta()) + 2 * hour, restore=True))
    clock(hour)
    with workflow.staff.engine.begin() as connection:
        learner_pin = workflow.version_for_new_enrollment(connection, ORG)
        assert learner_pin is not None and learner_pin.version == 1

    second = propose(workflow, proposal(2, clock(timedelta()) + hour))
    approve(workflow, second)
    advance(workflow, second, "execution")
    with pytest.raises(AuthorizationDenied, match="threshold_schedule_conflict"):
        propose(workflow, proposal(3, clock(timedelta()) + hour))
    clock(hour)
    with workflow.staff.engine.begin() as connection:
        second_pin = workflow.version_for_new_enrollment(connection, ORG)
        assert second_pin is not None and second_pin.version == 2

    restored = propose(workflow, proposal(1, clock(timedelta()) + hour, restore=True))
    approve(workflow, restored)
    advance(workflow, restored, "execution")
    with workflow.staff.engine.begin() as connection:
        assert workflow.version_for_new_enrollment(connection, ORG) == second_pin
    clock(hour)
    with workflow.staff.engine.begin() as connection:
        assert workflow.version_for_new_enrollment(connection, ORG) == learner_pin
        saved = find_policy_version(connection, second_pin)
        assert (
            saved is not None and saved.parameters.minimum_overall_score_percent == 70
        )
        assert saved.version == 2


def test_threshold_workflow_requires_all_distinct_scoped_authorities(
    workflow: EngagementThresholdWorkflow,
    clock: Callable[[timedelta], datetime],
) -> None:
    effective = clock(timedelta()) + timedelta(hours=2)
    with pytest.raises(ValidationError):
        ThresholdProposal.model_validate(
            {**proposal(1, effective).model_dump(), "minimum_overall_score_percent": 69}
        )
    with pytest.raises(AuthorizationDenied, match="threshold_assignment_required"):
        workflow.propose(
            ORG,
            session(OWNER_ID),
            proposal(1, effective),
            confirmed=True,
            correlation_id=uuid4(),
        )
    with pytest.raises(AuthorizationDenied, match="threshold_effective_date_in_past"):
        propose(workflow, proposal(1, clock(timedelta())))
    change = propose(workflow, proposal(1, effective))
    with pytest.raises(AuthorizationDenied, match="threshold_change_outside_scope"):
        workflow.advance(
            "unrelated",
            session(OTHER),
            change,
            "academic_review",
            confirmed=True,
            correlation_id=uuid4(),
        )
    with pytest.raises(AuthorizationDenied, match="threshold_academic_review_required"):
        advance(workflow, change, "owner_approval")
    with pytest.raises(AuthorizationDenied, match="threshold_assignment_required"):
        advance(workflow, change, "academic_review", STAFF)
    with workflow.staff.engine.begin() as connection:
        connection.execute(
            text("""
            INSERT INTO staff_authorization.assignment
                (id, organization_id, account_id, role, scope, policy_version, request_id)
            SELECT :id, organization_id, :proposer, role, scope, policy_version, :grant
            FROM staff_authorization.assignment WHERE account_id=:reviewer AND scope=:scope
        """),
            {
                "id": uuid4(),
                "proposer": STAFF,
                "reviewer": OTHER,
                "scope": SCOPE,
                "grant": connection.scalar(
                    text("""
                    INSERT INTO staff_authorization.grant_request
                        (id, organization_id, account_id, role, scope, policy_version, requester_id,
                         owner_assignment_id, requester_security_version, target_security_version, state)
                    SELECT :id, organization_id, :proposer, :role, :scope, 'v1', :owner, id, 0, 0, 'pending'
                    FROM staff_authorization.assignment WHERE role='organization_owner' AND organization_id=:org
                    RETURNING id
                 """),
                    {
                        "id": uuid4(),
                        "org": ORG,
                        "proposer": STAFF,
                        "role": REVIEWER,
                        "scope": SCOPE,
                        "owner": OWNER_ID,
                    },
                ),
            },
        )
    with pytest.raises(AuthorizationDenied, match="threshold_separation_required"):
        advance(workflow, change, "academic_review", STAFF)
    advance(workflow, change, "academic_review")
    with pytest.raises(AuthorizationDenied, match="threshold_owner_approval_required"):
        advance(workflow, change, "execution")
    advance(workflow, change, "owner_approval")
    forged = session(OTHER).model_copy(update={"accountId": STAFF})
    with pytest.raises(AuthorizationDenied, match="privileged_session_required"):
        workflow.advance(
            ORG, forged, change, "execution", confirmed=True, correlation_id=uuid4()
        )
    assert advance(workflow, change, "execution") == change


@pytest.mark.parametrize(
    "failure",
    ["expired", "reviewer_revoked", "scope_changed", "owner_membership_changed"],
)
def test_stale_approval_fails_closed(
    workflow: EngagementThresholdWorkflow,
    clock: Callable[[timedelta], datetime],
    failure: str,
) -> None:
    change = propose(workflow, proposal(1, clock(timedelta()) + timedelta(days=3)))
    approve(workflow, change)
    denied = {
        "expired": "threshold_approval_expired",
        "reviewer_revoked": "threshold_assignment_required",
        "scope_changed": "threshold_approval_stale",
        "owner_membership_changed": "threshold_approval_stale",
    }[failure]
    if failure == "expired":
        clock(timedelta(hours=24))
    else:
        sql = {
            "reviewer_revoked": "UPDATE staff_authorization.assignment SET revoked_at=now() WHERE role='academic_reviewer'",
            "scope_changed": "UPDATE staff_authorization.scope_policy SET operations=ARRAY['academic_review', 'other'] WHERE role='academic_reviewer'",
            "owner_membership_changed": "UPDATE staff_authorization.membership SET active=:active WHERE organization_id='program' AND account_id='owner'",
        }[failure]
        with workflow.staff.engine.begin() as connection:
            connection.execute(text(sql), {"active": False})
            if failure == "owner_membership_changed":
                connection.execute(text(sql), {"active": True})
    with pytest.raises(AuthorizationDenied, match=denied):
        advance(workflow, change, "execution")


def test_bound_approval_cannot_be_transferred_to_a_different_version(
    workflow: EngagementThresholdWorkflow,
    clock: Callable[[timedelta], datetime],
) -> None:
    now = clock(timedelta())
    first = propose(workflow, proposal(1, now + timedelta(hours=1)))
    other = propose(workflow, proposal(2, now + timedelta(hours=2)))
    approve(workflow, first)
    advance(workflow, other, "academic_review")
    with workflow.staff.engine.begin() as connection:
        connection.execute(
            text("""
            INSERT INTO policy_configuration.threshold_decision
                (change_id, stage, actor_id, authority, fingerprint, decided_at, expires_at)
            SELECT :other, stage, actor_id, authority, fingerprint, decided_at, expires_at
            FROM policy_configuration.threshold_decision WHERE change_id=:first AND stage='owner_approval'
        """),
            {"other": other, "first": first},
        )
    with pytest.raises(AuthorizationDenied, match="threshold_approval_stale"):
        advance(workflow, other, "execution")
    assert advance(workflow, first, "execution") == first


def test_competing_changes_and_audit_failure_cannot_repeat_effects(
    workflow: EngagementThresholdWorkflow,
    clock: Callable[[timedelta], datetime],
) -> None:
    now = clock(timedelta())
    first = propose(workflow, proposal(1, now + timedelta(hours=1)))
    other = propose(workflow, proposal(2, now + timedelta(hours=2)))
    approve(workflow, first)
    approve(workflow, other)
    with workflow.staff.engine.begin() as connection:
        connection.exec_driver_sql("""
            CREATE FUNCTION staff_authorization.synthetic_threshold_audit_fault() RETURNS trigger
            LANGUAGE plpgsql AS $$ BEGIN RAISE EXCEPTION 'synthetic failure'; END $$
        """)
        connection.exec_driver_sql("""
            CREATE CONSTRAINT TRIGGER synthetic_threshold_audit_fault AFTER INSERT ON staff_authorization.audit_event
            DEFERRABLE INITIALLY DEFERRED FOR EACH ROW
            EXECUTE FUNCTION staff_authorization.synthetic_threshold_audit_fault()
        """)
    with pytest.raises(AuthorizationDenied, match="authorization_store_unavailable"):
        advance(workflow, first, "execution")
    with workflow.staff.engine.begin() as connection:
        assert (
            connection.scalar(
                text(
                    "SELECT count(*) FROM policy_configuration.threshold_decision WHERE stage='execution'"
                )
            )
            == 0
        )
        connection.exec_driver_sql(
            "DROP TRIGGER synthetic_threshold_audit_fault ON staff_authorization.audit_event"
        )

    with ThreadPoolExecutor(max_workers=2) as executor:
        attempts = [
            executor.submit(advance, workflow, first, "execution") for _ in range(2)
        ]
        assert all(attempt.result() == first for attempt in attempts)
    with pytest.raises(AuthorizationDenied, match="threshold_schedule_changed"):
        advance(workflow, other, "execution")
    with workflow.staff.engine.connect() as connection:
        assert (
            connection.scalar(
                text(
                    "SELECT count(*) FROM policy_configuration.threshold_decision WHERE stage='execution'"
                )
            )
            == 1
        )
        assert (
            connection.scalar(
                text("""
            SELECT count(*) FROM staff_authorization.audit_event
            WHERE operation='threshold_execution' AND outcome='allowed'
                AND details->>'request_id'=:id AND details->>'idempotent' IS NULL
        """),
                {"id": str(first)},
            )
            == 1
        )
        assert (
            connection.scalar(
                text("""
            SELECT count(*) FROM policy_configuration.threshold_decision
            WHERE change_id=:id AND expires_at - decided_at = interval '24 hours'
        """),
                {"id": first},
            )
            == 2
        )
    with pytest.raises(DBAPIError, match="Engagement threshold history requires"):
        command.downgrade(migration_config(), "0008")


def test_threshold_history_is_private_and_append_only(
    workflow: EngagementThresholdWorkflow,
    clock: Callable[[timedelta], datetime],
    postgres_urls: tuple[URL, URL, URL],
) -> None:
    change = propose(workflow, proposal(1, clock(timedelta()) + timedelta(hours=1)))
    approve(workflow, change)
    advance(workflow, change, "execution")

    runtime = create_engine(postgres_urls[0])
    try:
        for table in ("threshold_change", "threshold_decision"):
            with (
                pytest.raises(
                    DBAPIError,
                    match="permission denied for schema policy_configuration",
                ),
                runtime.connect() as connection,
            ):
                connection.exec_driver_sql(
                    f"SELECT * FROM policy_configuration.{table}"
                )
    finally:
        runtime.dispose()

    for statement in (
        "UPDATE policy_configuration.threshold_change SET effective_at=effective_at",
        "DELETE FROM policy_configuration.threshold_decision",
        "TRUNCATE policy_configuration.threshold_decision",
    ):
        with (
            pytest.raises(
                DBAPIError, match="Policy configuration versions are immutable"
            ),
            workflow.staff.engine.begin() as connection,
        ):
            connection.exec_driver_sql(statement)

    with workflow.staff.engine.connect() as connection:
        assert (
            connection.scalar(
                text(
                    "SELECT count(*) FROM policy_configuration.threshold_decision WHERE change_id=:id"
                ),
                {"id": change},
            )
            == 3
        )
