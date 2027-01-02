"""Internal M1 assignment foundation. Deliberately has no HTTP entry point."""

import json
import logging
import re
from collections.abc import Callable, Mapping
from datetime import UTC, datetime, timedelta
from typing import Any
from uuid import UUID, uuid4

from sqlalchemy import Connection, Engine, text
from sqlalchemy.exc import SQLAlchemyError

from app.api.session import VerifiedSession
from app.platform.approval import approval_fingerprint
from app.platform.audit import AuditWriteError, append_staff_audit

logger = logging.getLogger(__name__)

OWNER = "organization_owner"
ADMINISTRATIVE = frozenset({"academic_administrator", "technical_administrator"})
BOOTSTRAP_POLICY = "m1-owner-bootstrap"


class AuthorizationDenied(Exception):
    """The requested authorization decision failed closed."""


def _require(condition: object, code: str) -> None:
    if not condition:
        raise AuthorizationDenied(code)


class StaffAssignments:
    def __init__(self, engine: Engine) -> None:
        self.engine = engine

    def audited_change[T](
        self,
        organization: str,
        actor: str,
        session: str,
        operation: str,
        correlation_id: UUID,
        work: Callable[[Connection], tuple[T, Mapping[str, Any]]],
        *,
        subject_id: UUID | None = None,
    ) -> T:
        try:
            with self.engine.begin() as connection:
                result, details = work(connection)
                append_staff_audit(
                    connection,
                    organization=organization,
                    actor=actor,
                    session=session,
                    operation=operation,
                    outcome="allowed",
                    correlation_id=correlation_id,
                    details=details,
                )
                return result
        except AuthorizationDenied as error:
            try:
                # The attempted change has rolled back. Persist the denial separately.
                with self.engine.begin() as connection:
                    append_staff_audit(
                        connection,
                        organization=organization,
                        actor=actor,
                        session=session,
                        operation=operation,
                        outcome="denied",
                        correlation_id=correlation_id,
                        details={"reason_code": str(error), "subject_id": subject_id},
                    )
            except (AuditWriteError, SQLAlchemyError):
                logger.error(
                    "Authorization denial audit unavailable, correlation_id=%s",
                    correlation_id,
                )
            raise
        except (AuditWriteError, SQLAlchemyError):
            logger.error(
                "Authorization transaction unavailable, correlation_id=%s",
                correlation_id,
            )
            raise AuthorizationDenied("authorization_store_unavailable") from None

    @staticmethod
    def lock_organization(
        connection: Connection, organization: str
    ) -> Mapping[str, Any]:
        row = (
            connection.execute(
                text("""
            SELECT * FROM staff_authorization.organization WHERE id=:org FOR UPDATE
        """),
                {"org": organization},
            )
            .mappings()
            .one_or_none()
        )
        _require(row is not None, "organization_unavailable")
        assert row is not None
        return dict(row)

    @staticmethod
    def _live_account(connection: Connection, organization: str, account: str) -> int:
        version = connection.execute(
            text("""
            SELECT u.security_version FROM auth."user" u
            JOIN staff_authorization.membership m ON m.account_id=u.id
            WHERE m.organization_id=:org AND m.active AND u.id=:account
                AND u.active AND u."emailVerified"
            FOR SHARE OF u, m
        """),
            {"org": organization, "account": account},
        ).scalar_one_or_none()
        if not isinstance(version, int):
            raise AuthorizationDenied("account_outside_active_membership")
        return version

    @staticmethod
    def _now(connection: Connection) -> datetime:
        return connection.execute(text("SELECT clock_timestamp()")).scalar_one()

    def require_staff_session(
        self, connection: Connection, actor: VerifiedSession, *, fresh: bool
    ) -> None:
        # Factor and credential changes lock the account before changing assurance.
        connection.execute(
            text('SELECT id FROM auth."user" WHERE id=:account FOR SHARE'),
            {"account": actor.accountId},
        ).scalar_one_or_none()
        now = self._now(connection)
        live = connection.execute(
            text("""
            SELECT s.staff_password_at, s.staff_mfa_at FROM auth.session s
            JOIN auth."user" u ON u.id=s."userId"
            JOIN auth.staff_factor f ON f.account_id=u.id
            WHERE s.id=:session AND u.id=:account AND s."expiresAt">clock_timestamp()
                AND u.active AND u."emailVerified" AND f.verified AND NOT s.recovery_only
                AND s.staff_security_version=u.security_version
                AND s.staff_mfa_at IS NOT NULL AND s.staff_password_at IS NOT NULL
            FOR SHARE OF s
        """),
            {"session": actor.sessionId, "account": actor.accountId},
        ).first()
        mfa = actor.mfaVerifiedAt
        _require(
            live
            and actor.active
            and actor.emailVerified
            and actor.expiresAt > now
            and mfa
            and mfa <= now,
            "privileged_session_required",
        )
        password = actor.passwordVerifiedAt
        if fresh:
            since = now - timedelta(minutes=10)
            _require(
                password and mfa and since <= password <= now and since <= mfa <= now,
                "fresh_assurance_required",
            )
        _require(
            live is not None
            and live.staff_password_at == password
            and live.staff_mfa_at == mfa,
            "session_assurance_mismatch",
        )

    def _owner(
        self,
        connection: Connection,
        organization: str,
        actor: VerifiedSession,
        *,
        fresh: bool,
    ) -> tuple[UUID, int]:
        self.lock_organization(connection, organization)
        security_version = self._live_account(connection, organization, actor.accountId)
        self.require_staff_session(connection, actor, fresh=fresh)
        assignment = connection.execute(
            text("""
            SELECT id FROM staff_authorization.assignment
            WHERE organization_id=:org AND account_id=:account AND role=:role
                AND scope=:scope AND revoked_at IS NULL
        """),
            {
                "org": organization,
                "account": actor.accountId,
                "role": OWNER,
                "scope": "organization:" + organization,
            },
        ).scalar_one_or_none()
        if not isinstance(assignment, UUID):
            raise AuthorizationDenied("owner_assignment_required")
        return assignment, security_version

    @staticmethod
    def _ordinary_policy(
        connection: Connection,
        organization: str,
        role: str,
        scope: str,
    ) -> str:
        _require(
            role != OWNER
            and bool(
                re.fullmatch(r"[A-Za-z0-9_.-]+:[A-Za-z0-9_.-]+:[A-Za-z0-9_.-]+", scope)
            ),
            "scope_or_role_not_grantable",
        )
        _require(role not in ADMINISTRATIVE, "independent_review_unavailable")
        row = (
            connection.execute(
                text("""
            SELECT policy_version, classification FROM staff_authorization.scope_policy
            WHERE organization_id=:org AND role=:role AND scope=:scope
                AND active AND cardinality(operations)>0
            FOR SHARE
        """),
                {"org": organization, "role": role, "scope": scope},
            )
            .mappings()
            .one_or_none()
        )
        _require(row is not None, "scope_not_approved")
        assert row is not None
        _require(row["classification"] == "ordinary", "independent_review_unavailable")
        return row["policy_version"]

    def bootstrap_owner(
        self,
        organization: str,
        target: str,
        *,
        operator_id: str,
        authorization_ref: str,
        correlation_id: UUID,
    ) -> UUID:
        """Only a controlled offline caller with verified approval may invoke this."""

        def work(connection: Connection) -> tuple[UUID, Mapping[str, Any]]:
            record = self.lock_organization(connection, organization)
            _require(
                operator_id
                and authorization_ref
                and record["initial_owner_id"] == target
                and record["bootstrap_authorization_ref"] == authorization_ref
                and record["bootstrap_operator_id"] == operator_id
                and record["bootstrap_ready"],
                "bootstrap_authorization_mismatch",
            )
            _require(record["bootstrapped_at"] is None, "bootstrap_already_consumed")
            self._live_account(connection, organization, target)
            assignment = uuid4()
            scope = "organization:" + organization
            connection.execute(
                text("""
                INSERT INTO staff_authorization.assignment
                    (id, organization_id, account_id, role, scope, policy_version)
                VALUES (:id, :org, :target, :role, :scope, :policy)
            """),
                {
                    "id": assignment,
                    "org": organization,
                    "target": target,
                    "role": OWNER,
                    "scope": scope,
                    "policy": BOOTSTRAP_POLICY,
                },
            )
            connection.execute(
                text("""
                UPDATE staff_authorization.organization SET bootstrapped_at=clock_timestamp()
                WHERE id=:org
            """),
                {"org": organization},
            )
            return assignment, {
                "target": target,
                "role": OWNER,
                "scope": scope,
                "policy_version": BOOTSTRAP_POLICY,
                "assignment_id": assignment,
                "to_state": "active",
                "bootstrap_authorization_ref": record["bootstrap_authorization_ref"],
                "reason_code": "bootstrap_authorization_verified",
            }

        return self.audited_change(
            organization,
            operator_id,
            "offline",
            "bootstrap_owner",
            correlation_id,
            work,
        )

    def request_grant(
        self,
        organization: str,
        actor: VerifiedSession,
        target: str,
        role: str,
        scope: str,
        *,
        reason: str,
        correlation_id: UUID,
    ) -> UUID:
        def work(connection: Connection) -> tuple[UUID, Mapping[str, Any]]:
            owner, actor_version = self._owner(
                connection, organization, actor, fresh=True
            )
            _require(target != actor.accountId, "self_grant_denied")
            target_version = self._live_account(connection, organization, target)
            policy = self._ordinary_policy(connection, organization, role, scope)
            _require(1 <= len(reason.strip()) <= 250, "reason_required")
            values = {
                "org": organization,
                "target": target,
                "role": role,
                "scope": scope,
            }
            existing = connection.execute(
                text("""
                SELECT 1 FROM staff_authorization.assignment
                WHERE organization_id=:org AND account_id=:target AND role=:role
                    AND scope=:scope AND revoked_at IS NULL
                UNION ALL
                SELECT 1 FROM staff_authorization.grant_request
                WHERE organization_id=:org AND account_id=:target AND role=:role
                    AND scope=:scope AND state IN ('pending', 'approved')
            """),
                values,
            ).first()
            _require(not existing, "duplicate_grant")
            request_id = uuid4()
            connection.execute(
                text("""
                INSERT INTO staff_authorization.grant_request (
                    id, organization_id, account_id, role, scope, policy_version,
                    requester_id, owner_assignment_id, requester_security_version,
                    target_security_version, state
                ) VALUES (
                    :id, :org, :target, :role, :scope, :policy, :actor, :owner,
                    :actor_version, :target_version, 'pending'
                )
            """),
                {
                    **values,
                    "id": request_id,
                    "policy": policy,
                    "actor": actor.accountId,
                    "owner": owner,
                    "actor_version": actor_version,
                    "target_version": target_version,
                },
            )
            return request_id, {
                "target": target,
                "role": role,
                "scope": scope,
                "policy_version": policy,
                "request_id": request_id,
                "to_state": "pending",
                "authority_assignment_id": owner,
                "reason_code": "grant_request_submitted",
            }

        return self.audited_change(
            organization,
            actor.accountId,
            actor.sessionId,
            "request_grant",
            correlation_id,
            work,
        )

    @staticmethod
    def _grant(
        connection: Connection, organization: str, request_id: UUID
    ) -> Mapping[str, Any]:
        row = (
            connection.execute(
                text("""
            SELECT * FROM staff_authorization.grant_request
            WHERE id=:id AND organization_id=:org FOR UPDATE
        """),
                {"id": request_id, "org": organization},
            )
            .mappings()
            .one_or_none()
        )
        _require(row is not None, "grant_outside_scope")
        assert row is not None
        return dict(row)

    @staticmethod
    def _grant_details(
        row: Mapping[str, Any], to_state: str, owner: UUID, reason_code: str
    ) -> dict[str, Any]:
        return {
            "request_id": row["id"],
            "target": row["account_id"],
            "role": row["role"],
            "scope": row["scope"],
            "policy_version": row["policy_version"],
            "prior_state": row["state"],
            "to_state": to_state,
            "authority_assignment_id": owner,
            "reason_code": reason_code,
        }

    @staticmethod
    def _grant_approval_evidence(
        connection: Connection, row: Mapping[str, Any]
    ) -> dict[str, int]:
        # Membership and policy rows are already locked by the authority checks.
        return dict(
            connection.execute(
                text("""
                SELECT reviewer.approval_revision AS reviewer_membership,
                    target.approval_revision AS target_membership,
                    policy.approval_revision AS scope_policy
                FROM staff_authorization.scope_policy policy
                JOIN staff_authorization.membership reviewer
                    ON reviewer.organization_id=policy.organization_id AND reviewer.account_id=:requester_id
                JOIN staff_authorization.membership target
                    ON target.organization_id=policy.organization_id AND target.account_id=:account_id
                WHERE policy.organization_id=:organization_id AND policy.role=:role AND policy.scope=:scope
                """),
                dict(row),
            )
            .mappings()
            .one()
        )

    @staticmethod
    def _grant_approval_fingerprint(
        row: Mapping[str, Any],
        *,
        version: int,
        reviewer: str,
        expires: datetime,
        evidence: Mapping[str, int],
    ) -> str:
        # Only server-derived identifiers and versions enter the canonical payload.
        payload = {
            "action": "execute_grant",
            "request_id": str(row["id"]),
            "version": version,
            "organization": row["organization_id"],
            "requester": row["requester_id"],
            "target": row["account_id"],
            "role": row["role"],
            "scope": row["scope"],
            "policy_version": row["policy_version"],
            "reviewer": reviewer,
            "owner_assignment": str(row["owner_assignment_id"]),
            "reviewer_security_version": row["requester_security_version"],
            "target_security_version": row["target_security_version"],
            "expires_at": expires.astimezone(UTC).isoformat(),
            "evidence": dict(evidence),
        }
        return approval_fingerprint(payload)

    def decide_grant(
        self,
        organization: str,
        actor: VerifiedSession,
        request_id: UUID,
        *,
        version: int,
        approve: bool,
        confirmed: bool,
        reason: str,
        correlation_id: UUID,
    ) -> None:
        operation = "approve_grant" if approve else "reject_grant"

        def work(connection: Connection) -> tuple[None, Mapping[str, Any]]:
            owner, actor_version = self._owner(
                connection, organization, actor, fresh=True
            )
            _require(
                confirmed and 1 <= len(reason.strip()) <= 250,
                "confirmation_or_reason_missing",
            )
            row = self._grant(connection, organization, request_id)
            _require(
                row["state"] == "pending" and row["version"] == version,
                "stale_grant_request",
            )
            expires = None
            binding = None
            if approve:
                _require(
                    row["owner_assignment_id"] == owner
                    and row["requester_id"] == actor.accountId
                    and row["account_id"] != actor.accountId
                    and row["requester_security_version"] == actor_version,
                    "grant_authority_changed",
                )
                _require(
                    self._live_account(connection, organization, row["account_id"])
                    == row["target_security_version"],
                    "grant_target_changed",
                )
                policy = self._ordinary_policy(
                    connection, organization, row["role"], row["scope"]
                )
                _require(policy == row["policy_version"], "scope_policy_changed")
                expires = self._now(connection) + timedelta(hours=24)
                evidence = self._grant_approval_evidence(connection, row)
                binding = json.dumps(
                    {
                        "evidence": evidence,
                        "fingerprint": self._grant_approval_fingerprint(
                            row,
                            version=version + 1,
                            reviewer=actor.accountId,
                            expires=expires,
                            evidence=evidence,
                        ),
                    }
                )
            state = "approved" if approve else "rejected"
            connection.execute(
                text("""
                UPDATE staff_authorization.grant_request
                SET state=:state, version=version+1, approver_id=:approver,
                    approval_expires_at=:expires, approval_binding=CAST(:binding AS jsonb)
                WHERE id=:id
            """),
                {
                    "id": request_id,
                    "state": state,
                    "approver": actor.accountId if approve else None,
                    "expires": expires,
                    "binding": binding,
                },
            )
            details = self._grant_details(
                row,
                state,
                owner,
                "approval_confirmed" if approve else "rejection_confirmed",
            )
            if approve:
                details["approval_version"] = version + 1
            return None, details

        self.audited_change(
            organization,
            actor.accountId,
            actor.sessionId,
            operation,
            correlation_id,
            work,
            subject_id=request_id,
        )

    def execute_grant(
        self,
        organization: str,
        actor: VerifiedSession,
        request_id: UUID,
        *,
        version: int,
        confirmed: bool,
        reason: str,
        correlation_id: UUID,
    ) -> UUID:
        def work(connection: Connection) -> tuple[UUID, Mapping[str, Any]]:
            owner, actor_version = self._owner(
                connection, organization, actor, fresh=True
            )
            _require(
                confirmed and 1 <= len(reason.strip()) <= 250,
                "confirmation_or_reason_missing",
            )
            row = self._grant(connection, organization, request_id)
            _require(
                row["owner_assignment_id"] == owner
                and row["requester_id"] == actor.accountId
                and row["approver_id"] == actor.accountId
                and row["account_id"] != actor.accountId
                and row["requester_security_version"] == actor_version,
                "grant_authority_changed",
            )
            details = self._grant_details(
                row, "executed", owner, "grant_execution_confirmed"
            )
            details["approval_version"] = version
            replay = row["state"] == "executed" and row["version"] == version + 1
            _require(
                replay or (row["state"] == "approved" and row["version"] == version),
                "stale_or_expired_approval",
            )
            expires = row["approval_expires_at"]
            _require(
                replay or expires > self._now(connection), "stale_or_expired_approval"
            )
            binding = row["approval_binding"]
            _require(isinstance(binding, dict), "unbound_approval")
            evidence = binding.get("evidence")
            _require(isinstance(evidence, dict), "unbound_approval")
            _require(
                binding.get("fingerprint")
                == self._grant_approval_fingerprint(
                    row,
                    version=version,
                    reviewer=actor.accountId,
                    expires=expires,
                    evidence=evidence,
                ),
                "approval_payload_mismatch",
            )
            if replay:
                # Return the committed effect without reopening the approval or assignment.
                existing = connection.execute(
                    text("""
                    SELECT id FROM staff_authorization.assignment
                    WHERE request_id=:id AND organization_id=:organization_id AND account_id=:account_id
                        AND role=:role AND scope=:scope AND policy_version=:policy_version
                """),
                    dict(row),
                ).scalar_one_or_none()
                if not isinstance(existing, UUID):
                    raise AuthorizationDenied("approval_effect_unavailable")
                return existing, {
                    **details,
                    "assignment_id": existing,
                    "idempotent": True,
                }
            _require(
                self._live_account(connection, organization, row["account_id"])
                == row["target_security_version"],
                "grant_target_changed",
            )
            policy = self._ordinary_policy(
                connection, organization, row["role"], row["scope"]
            )
            _require(policy == row["policy_version"], "scope_policy_changed")
            _require(
                evidence == self._grant_approval_evidence(connection, row),
                "approval_evidence_changed",
            )
            _require(expires > self._now(connection), "stale_or_expired_approval")
            assignment = uuid4()
            connection.execute(
                text("""
                INSERT INTO staff_authorization.assignment
                    (id, organization_id, account_id, role, scope, policy_version, request_id)
                VALUES (:id, :org, :target, :role, :scope, :policy, :request)
            """),
                {
                    "id": assignment,
                    "org": organization,
                    "target": row["account_id"],
                    "role": row["role"],
                    "scope": row["scope"],
                    "policy": policy,
                    "request": request_id,
                },
            )
            connection.execute(
                text("""
                UPDATE staff_authorization.grant_request SET state='executed', version=version+1
                WHERE id=:id
            """),
                {"id": request_id},
            )
            return assignment, {**details, "assignment_id": assignment}

        return self.audited_change(
            organization,
            actor.accountId,
            actor.sessionId,
            "execute_grant",
            correlation_id,
            work,
            subject_id=request_id,
        )

    def cancel_grant(
        self,
        organization: str,
        actor: VerifiedSession,
        request_id: UUID,
        *,
        version: int,
        confirmed: bool,
        reason: str,
        correlation_id: UUID,
    ) -> None:
        def work(connection: Connection) -> tuple[None, Mapping[str, Any]]:
            owner, _ = self._owner(connection, organization, actor, fresh=True)
            _require(
                confirmed and 1 <= len(reason.strip()) <= 250,
                "confirmation_or_reason_missing",
            )
            row = self._grant(connection, organization, request_id)
            _require(
                row["state"] in {"pending", "approved"} and row["version"] == version,
                "stale_grant_request",
            )
            connection.execute(
                text("""
                UPDATE staff_authorization.grant_request SET state='cancelled', version=version+1
                WHERE id=:id
            """),
                {"id": request_id},
            )
            return None, self._grant_details(
                row, "cancelled", owner, "cancellation_confirmed"
            )

        self.audited_change(
            organization,
            actor.accountId,
            actor.sessionId,
            "cancel_grant",
            correlation_id,
            work,
            subject_id=request_id,
        )

    def revoke(
        self,
        organization: str,
        actor: VerifiedSession,
        assignment_id: UUID,
        *,
        target: str,
        version: int,
        confirmed: bool,
        reason: str,
        correlation_id: UUID,
    ) -> None:
        def work(connection: Connection) -> tuple[None, Mapping[str, Any]]:
            owner, _ = self._owner(connection, organization, actor, fresh=True)
            _require(
                confirmed and 1 <= len(reason.strip()) <= 250,
                "confirmation_or_reason_missing",
            )
            row = (
                connection.execute(
                    text("""
                SELECT * FROM staff_authorization.assignment
                WHERE id=:id AND organization_id=:org AND account_id=:target FOR UPDATE
            """),
                    {"id": assignment_id, "org": organization, "target": target},
                )
                .mappings()
                .one_or_none()
            )
            _require(
                row is not None and row["role"] != OWNER and target != actor.accountId,
                "assignment_not_revocable",
            )
            assert row is not None
            details = {
                "assignment_id": assignment_id,
                "target": target,
                "role": row["role"],
                "scope": row["scope"],
                "policy_version": row["policy_version"],
                "request_id": row["request_id"],
                "prior_state": "active",
                "to_state": "revoked",
                "authority_assignment_id": owner,
                "reason_code": "revocation_confirmed",
            }
            if row["revoked_at"] is not None and row["version"] == version + 1:
                return None, {**details, "prior_state": "revoked", "idempotent": True}
            _require(
                row["revoked_at"] is None and row["version"] == version,
                "stale_assignment",
            )
            connection.execute(
                text("""
                UPDATE staff_authorization.assignment SET revoked_at=clock_timestamp(), version=version+1
                WHERE id=:id
            """),
                {"id": assignment_id},
            )
            return None, details

        self.audited_change(
            organization,
            actor.accountId,
            actor.sessionId,
            "revoke_assignment",
            correlation_id,
            work,
            subject_id=assignment_id,
        )

    def list_assignments(
        self,
        organization: str,
        actor: VerifiedSession,
        *,
        correlation_id: UUID,
    ) -> list[dict[str, Any]]:
        def work(
            connection: Connection,
        ) -> tuple[list[dict[str, Any]], Mapping[str, Any]]:
            owner, _ = self._owner(connection, organization, actor, fresh=False)
            rows = connection.execute(
                text("""
                SELECT id, account_id, role, scope, granted_at, revoked_at, version
                FROM staff_authorization.assignment WHERE organization_id=:org
                ORDER BY granted_at, id
            """),
                {"org": organization},
            ).mappings()
            return [dict(row) for row in rows], {
                "authority_assignment_id": owner,
                "reason_code": "scoped_metadata_read",
            }

        return self.audited_change(
            organization,
            actor.accountId,
            actor.sessionId,
            "read_assignments",
            correlation_id,
            work,
        )

    def list_grant_requests(
        self,
        organization: str,
        actor: VerifiedSession,
        *,
        correlation_id: UUID,
    ) -> list[dict[str, Any]]:
        def work(
            connection: Connection,
        ) -> tuple[list[dict[str, Any]], Mapping[str, Any]]:
            owner, _ = self._owner(connection, organization, actor, fresh=False)
            rows = connection.execute(
                text("""
                SELECT id, account_id, role, scope, state, version,
                    approval_expires_at, created_at
                FROM staff_authorization.grant_request WHERE organization_id=:org
                ORDER BY created_at, id
            """),
                {"org": organization},
            ).mappings()
            return [dict(row) for row in rows], {
                "authority_assignment_id": owner,
                "reason_code": "scoped_metadata_read",
            }

        return self.audited_change(
            organization,
            actor.accountId,
            actor.sessionId,
            "read_grant_requests",
            correlation_id,
            work,
        )

    def require_scoped_operation(
        self,
        connection: Connection,
        organization: str,
        actor: VerifiedSession,
        *,
        role: str,
        scope: str,
        operation: str,
        fresh: bool = False,
    ) -> UUID:
        """Check the exact grant in the caller's domain transaction.

        Domain operations must also scope their own queries and apply their current
        resource, access, assurance and approval conditions in that transaction.
        """
        try:
            _require(connection.in_transaction(), "domain_transaction_required")
            self.lock_organization(connection, organization)
            self.require_staff_session(connection, actor, fresh=fresh)
            row = connection.execute(
                text("""
                SELECT a.id FROM staff_authorization.assignment a
                JOIN staff_authorization.scope_policy p ON p.organization_id=a.organization_id
                    AND p.role=a.role AND p.scope=a.scope AND p.policy_version=a.policy_version
                JOIN staff_authorization.membership m ON m.organization_id=a.organization_id
                    AND m.account_id=a.account_id
                JOIN auth."user" u ON u.id=a.account_id
                JOIN auth.session s ON s."userId"=u.id AND s.id=:session
                WHERE a.organization_id=:org AND a.account_id=:account
                    AND a.role=:role AND a.scope=:scope AND a.revoked_at IS NULL
                    AND p.active AND p.classification='ordinary'
                    AND :operation = ANY(p.operations)
                    AND m.active AND u.active AND u."emailVerified"
                    AND s."expiresAt">clock_timestamp()
                FOR SHARE OF p, m, u, s
            """),
                {
                    "org": organization,
                    "account": actor.accountId,
                    "session": actor.sessionId,
                    "role": role,
                    "scope": scope,
                    "operation": operation,
                },
            ).scalar_one_or_none()
            if not isinstance(row, UUID):
                raise AuthorizationDenied("operation_outside_assignment")
            return row
        except SQLAlchemyError:
            raise AuthorizationDenied("authorization_store_unavailable") from None
