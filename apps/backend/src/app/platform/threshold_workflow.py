"""Internal engagement threshold workflow. No runtime or API entry point."""

from collections.abc import Mapping
from datetime import UTC, datetime, timedelta
from json import dumps
from typing import Any, Literal
from uuid import UUID, uuid4

from pydantic import AwareDatetime
from sqlalchemy import Connection, Engine, text

from app.api.session import VerifiedSession
from app.authorization import OWNER, StaffAssignments, _require
from app.platform.approval import approval_fingerprint
from app.platform.policy_configuration import (
    ENGAGEMENT_THRESHOLD_V1,
    PolicyVersion,
    PolicyVersionRef,
    find_policy_version,
)

POLICY_KEY = "engagement-passing-threshold"
SCOPE = "policy:engagement:passing-threshold"
WORKFLOW_POLICY = "engagement-threshold-workflow-v1"
ADMIN = "academic_administrator"
REVIEWER = "academic_reviewer"
Stage = Literal["academic_review", "owner_approval", "execution"]


class ThresholdProposal(PolicyVersionRef):
    action: Literal["activate", "restore"]
    effective_at: AwareDatetime


class EngagementThresholdWorkflow:
    def __init__(self, engine: Engine) -> None:
        self.staff = StaffAssignments(engine)

    @staticmethod
    def _now(connection: Connection) -> datetime:
        return connection.execute(text("SELECT clock_timestamp()")).scalar_one()

    @staticmethod
    def _authority(
        connection: Connection,
        organization: str,
        account: str,
        role: str,
        operation: str,
    ) -> dict[str, Any]:
        scope = f"organization:{organization}" if role == OWNER else SCOPE
        row = (
            connection.execute(
                text("""
            SELECT a.id::text AS assignment, a.version AS assignment_version,
                a.policy_version, m.approval_revision AS membership, u.security_version
            FROM staff_authorization.assignment a
            JOIN staff_authorization.membership m
                ON m.account_id=a.account_id AND m.organization_id=a.organization_id
            JOIN auth."user" u ON u.id=a.account_id
            WHERE a.organization_id=:org AND a.account_id=:account AND a.role=:role AND a.scope=:scope
                AND a.revoked_at IS NULL AND m.active AND u.active AND u."emailVerified"
            FOR SHARE OF a, m, u
        """),
                {"org": organization, "account": account, "role": role, "scope": scope},
            )
            .mappings()
            .one_or_none()
        )
        _require(row is not None, "threshold_assignment_required")
        assert row is not None
        authority = dict(row)
        if role != OWNER:
            scope_revision = connection.scalar(
                text("""
                SELECT approval_revision FROM staff_authorization.scope_policy
                WHERE organization_id=:org AND role=:role AND scope=:scope AND active
                    AND classification=:classification AND policy_version=:version
                    AND :operation = ANY(operations)
                FOR SHARE
            """),
                {
                    "org": organization,
                    "role": role,
                    "scope": scope,
                    "operation": operation,
                    "version": row["policy_version"],
                    "classification": "high_privilege" if role == ADMIN else "ordinary",
                },
            )
            _require(
                scope_revision is not None, "threshold_operation_outside_assignment"
            )
            authority["scope_revision"] = scope_revision
        return authority

    @staticmethod
    def _latest(
        connection: Connection, organization: str, *, as_of: datetime | None = None
    ) -> Mapping[str, Any] | None:
        row = (
            connection.execute(
                text("""
            SELECT c.id, c.version, c.effective_at
            FROM policy_configuration.threshold_change c
            JOIN policy_configuration.threshold_decision d ON d.change_id=c.id AND d.stage='execution'
            WHERE c.organization_id=:org AND (CAST(:as_of AS timestamptz) IS NULL OR c.effective_at<=:as_of)
            ORDER BY c.effective_at DESC LIMIT 1
        """),
                {"org": organization, "as_of": as_of},
            )
            .mappings()
            .one_or_none()
        )
        return dict(row) if row is not None else None

    def version_for_new_enrollment(
        self, connection: Connection, organization: str
    ) -> PolicyVersionRef | None:
        """Resolve under the enrollment transaction's lock. Store the returned key and version once."""
        _require(connection.in_transaction(), "domain_transaction_required")
        self.staff.lock_organization(connection, organization)
        row = self._latest(connection, organization, as_of=self._now(connection))
        if row is None:
            return None
        reference = PolicyVersionRef(policy_key=POLICY_KEY, version=row["version"])
        _require(
            find_policy_version(connection, reference) is not None,
            "threshold_version_unavailable",
        )
        return reference

    def _validate_schedule(
        self,
        connection: Connection,
        organization: str,
        proposal: ThresholdProposal,
        prior: Mapping[str, Any] | None,
    ) -> None:
        now = self._now(connection)
        _require(proposal.effective_at > now, "threshold_effective_date_in_past")
        if prior is not None:
            _require(
                proposal.effective_at > prior["effective_at"],
                "threshold_schedule_conflict",
            )
            _require(
                proposal.version != prior["version"],
                "threshold_version_already_scheduled",
            )
        previously_scheduled = connection.scalar(
            text("""
            SELECT min(c.effective_at)
            FROM policy_configuration.threshold_change c
            JOIN policy_configuration.threshold_decision d ON d.change_id=c.id AND d.stage='execution'
            WHERE c.organization_id=:org AND c.version=:version
        """),
            {"org": organization, "version": proposal.version},
        )
        if proposal.action == "restore":
            _require(
                previously_scheduled is not None and previously_scheduled <= now,
                "threshold_target_not_previously_effective",
            )
        else:
            _require(previously_scheduled is None, "threshold_restoration_required")

    @staticmethod
    def _details(
        change_id: UUID,
        version: int,
        role: str,
        authority: Mapping[str, Any],
        stage: str,
    ) -> dict[str, object]:
        return {
            "request_id": change_id,
            "policy_version": f"{POLICY_KEY}:{version}",
            "role": role,
            "scope": SCOPE,
            "authority_assignment_id": UUID(authority["assignment"]),
            "to_state": stage,
            "reason_code": f"threshold_{stage}",
        }

    def propose(
        self,
        organization: str,
        actor: VerifiedSession,
        proposal: ThresholdProposal,
        *,
        confirmed: bool,
        correlation_id: UUID,
    ) -> UUID:
        def work(connection: Connection) -> tuple[UUID, Mapping[str, object]]:
            self.staff.lock_organization(connection, organization)
            self.staff.require_staff_session(connection, actor, fresh=True)
            authority = self._authority(
                connection, organization, actor.accountId, ADMIN, "propose"
            )
            _require(confirmed, "confirmation_required")
            # Revalidate the typed command at the domain boundary, including timezone and action.
            proposed = ThresholdProposal.model_validate(proposal.model_dump())
            prior = self._latest(connection, organization)
            self._validate_schedule(connection, organization, proposed, prior)
            version = find_policy_version(connection, proposed)
            if proposed.action == "activate":
                expected = PolicyVersion.model_validate(
                    {
                        "policy_key": POLICY_KEY,
                        "version": proposed.version,
                        "schema_version": 1,
                        "applicability": "engagement_assessment",
                        "proposed_effective_at": proposed.effective_at,
                        "parameters": {
                            "minimum_overall_score_percent": ENGAGEMENT_THRESHOLD_V1
                        },
                    }
                )
                if version is None:
                    connection.execute(
                        text("""
                        INSERT INTO policy_configuration.version
                            (policy_key, version, schema_version, applicability, proposed_effective_at, parameters)
                        VALUES (:policy_key, :version, :schema_version, :applicability,
                            :proposed_effective_at, CAST(:parameters AS jsonb))
                        ON CONFLICT (policy_key, version) DO NOTHING
                    """),
                        {
                            **expected.model_dump(),
                            "parameters": expected.parameters.model_dump_json(),
                        },
                    )
                    version = find_policy_version(connection, proposed)
                _require(version == expected, "threshold_version_conflict")
            _require(version is not None, "threshold_version_unavailable")
            change_id = uuid4()
            connection.execute(
                text("""
                INSERT INTO policy_configuration.threshold_change
                    (id, organization_id, policy_key, version, action, effective_at, prior_change_id,
                     proposer_id, proposer_authority, proposed_at)
                VALUES (:id, :org, :key, :version, :action, :effective, :prior,
                    :actor, CAST(:authority AS jsonb), :now)
            """),
                {
                    "id": change_id,
                    "org": organization,
                    "key": POLICY_KEY,
                    "version": proposed.version,
                    "action": proposed.action,
                    "effective": proposed.effective_at,
                    "prior": None if prior is None else prior["id"],
                    "actor": actor.accountId,
                    "authority": dumps(authority),
                    "now": self._now(connection),
                },
            )
            return change_id, self._details(
                change_id, proposed.version, ADMIN, authority, "proposed"
            )

        return self.staff.audited_change(
            organization,
            actor.accountId,
            actor.sessionId,
            "propose_threshold",
            correlation_id,
            work,
        )

    @staticmethod
    def _fingerprint(
        change: Mapping[str, Any],
        version: PolicyVersion,
        stage: Stage,
        actor: str,
        authority: Mapping[str, object],
        expires: datetime | None,
        preceding: str | None,
    ) -> str:
        return approval_fingerprint(
            {
                "workflow_policy": WORKFLOW_POLICY,
                "stage": stage,
                "action": change["action"],
                "change_id": str(change["id"]),
                "organization": change["organization_id"],
                "prior_change": str(change["prior_change_id"]),
                "proposer": change["proposer_id"],
                "proposer_authority": change["proposer_authority"],
                "effective_at": change["effective_at"].astimezone(UTC).isoformat(),
                "policy_version": version.model_dump(
                    mode="json", exclude={"proposed_effective_at"}
                ),
                "original_proposed_date": version.proposed_effective_at.astimezone(
                    UTC
                ).isoformat(),
                "actor": actor,
                "authority": dict(authority),
                "preceding": preceding,
                "expires_at": None
                if expires is None
                else expires.astimezone(UTC).isoformat(),
            }
        )

    def _validated_approval(
        self,
        connection: Connection,
        change: Mapping[str, Any],
        version: PolicyVersion,
        decision: Mapping[str, Any],
        stage: Literal["academic_review", "owner_approval"],
        preceding: str | None,
    ) -> str:
        role = REVIEWER if stage == "academic_review" else OWNER
        current = self._authority(
            connection, change["organization_id"], decision["actor_id"], role, stage
        )
        expires = decision["expires_at"]
        _require(expires > self._now(connection), "threshold_approval_expired")
        fingerprint = self._fingerprint(
            change, version, stage, decision["actor_id"], current, expires, preceding
        )
        _require(fingerprint == decision["fingerprint"], "threshold_approval_stale")
        return fingerprint

    def advance(
        self,
        organization: str,
        actor: VerifiedSession,
        change_id: UUID,
        stage: Stage,
        *,
        confirmed: bool,
        correlation_id: UUID,
    ) -> UUID:
        _require(
            stage in ("academic_review", "owner_approval", "execution"),
            "threshold_unknown_stage",
        )

        def work(connection: Connection) -> tuple[UUID, Mapping[str, object]]:
            self.staff.lock_organization(connection, organization)
            self.staff.require_staff_session(connection, actor, fresh=True)
            _require(confirmed, "confirmation_required")
            change = (
                connection.execute(
                    text("""
                SELECT * FROM policy_configuration.threshold_change WHERE organization_id=:org AND id=:id
            """),
                    {"org": organization, "id": change_id},
                )
                .mappings()
                .one_or_none()
            )
            _require(change is not None, "threshold_change_outside_scope")
            assert change is not None
            change = dict(change)
            role = {
                "academic_review": REVIEWER,
                "owner_approval": OWNER,
                "execution": ADMIN,
            }[stage]
            operation = change["action"] if stage == "execution" else stage
            authority = self._authority(
                connection, organization, actor.accountId, role, operation
            )
            proposer = change["proposer_id"]
            if stage != "execution":
                _require(actor.accountId != proposer, "threshold_separation_required")
            version = find_policy_version(
                connection,
                PolicyVersionRef(policy_key=POLICY_KEY, version=change["version"]),
            )
            _require(version is not None, "threshold_version_unavailable")
            assert version is not None
            rows = connection.execute(
                text("""
                SELECT * FROM policy_configuration.threshold_decision WHERE change_id=:id
            """),
                {"id": change_id},
            ).mappings()
            decisions = {row["stage"]: dict(row) for row in rows}
            details = self._details(change_id, version.version, role, authority, stage)
            if stage == "execution" and stage in decisions:
                existing = decisions[stage]
                _require(
                    existing["actor_id"] == actor.accountId,
                    "threshold_receipt_outside_scope",
                )
                return change_id, {**details, "idempotent": True}
            _require(stage not in decisions, "threshold_decision_already_recorded")
            prior = self._latest(connection, organization)
            _require(
                change["prior_change_id"] == (None if prior is None else prior["id"]),
                "threshold_schedule_changed",
            )
            proposal = ThresholdProposal(
                policy_key=POLICY_KEY,
                version=version.version,
                action=change["action"],
                effective_at=change["effective_at"],
            )
            self._validate_schedule(connection, organization, proposal, prior)
            proposer_authority = self._authority(
                connection, organization, proposer, ADMIN, "propose"
            )
            _require(
                proposer_authority == change["proposer_authority"],
                "threshold_proposer_authority_changed",
            )

            preceding = None
            if stage != "academic_review":
                review = decisions.get("academic_review")
                _require(review is not None, "threshold_academic_review_required")
                assert review is not None
                _require(
                    review["actor_id"] not in (proposer, actor.accountId),
                    "threshold_separation_required",
                )
                preceding = self._validated_approval(
                    connection, change, version, review, "academic_review", None
                )
            if stage == "execution":
                owner = decisions.get("owner_approval")
                _require(owner is not None, "threshold_owner_approval_required")
                assert owner is not None
                _require(
                    owner["actor_id"] != actor.accountId,
                    "threshold_separation_required",
                )
                preceding = self._validated_approval(
                    connection, change, version, owner, "owner_approval", preceding
                )
            now = self._now(connection)
            _require(now < change["effective_at"], "threshold_effective_date_in_past")
            if stage == "execution":
                _require(
                    now
                    < min(
                        decisions["academic_review"]["expires_at"],
                        decisions["owner_approval"]["expires_at"],
                    ),
                    "threshold_approval_expired",
                )
            expires = (
                None
                if stage == "execution"
                else now.astimezone(UTC) + timedelta(hours=24)
            )
            fingerprint = self._fingerprint(
                change, version, stage, actor.accountId, authority, expires, preceding
            )
            connection.execute(
                text("""
                INSERT INTO policy_configuration.threshold_decision
                    (change_id, stage, actor_id, authority, fingerprint, decided_at, expires_at)
                VALUES (:id, :stage, :actor, CAST(:authority AS jsonb), :fingerprint, :now, :expires)
            """),
                {
                    "id": change_id,
                    "stage": stage,
                    "actor": actor.accountId,
                    "authority": dumps(authority),
                    "fingerprint": fingerprint,
                    "now": now,
                    "expires": expires,
                },
            )
            return change_id, details

        return self.staff.audited_change(
            organization,
            actor.accountId,
            actor.sessionId,
            f"threshold_{stage}",
            correlation_id,
            work,
            subject_id=change_id,
        )
