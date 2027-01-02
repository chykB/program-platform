"""Append the early staff authorization audit record in the caller's transaction."""

from collections.abc import Mapping
from json import dumps
from typing import Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, ValidationError
from sqlalchemy import Connection, text


class AuditWriteError(RuntimeError):
    """The required audit record cannot be safely written."""


class StaffAuditDetails(BaseModel):
    # Accept authority and resource references, never free text or request payloads.
    model_config = ConfigDict(extra="forbid", strict=True)

    target: str | None = None
    role: str | None = None
    scope: str | None = None
    policy_version: str | None = None
    authority_assignment_id: UUID | None = None
    bootstrap_authorization_ref: str | None = None
    request_id: UUID | None = None
    assignment_id: UUID | None = None
    subject_id: UUID | None = None
    approval_version: int | None = Field(default=None, ge=1)
    prior_state: str | None = None
    to_state: str | None = None
    idempotent: bool | None = None
    reason_code: str = Field(pattern=r"^[a-z][a-z0-9_]{1,79}$")


def append_staff_audit(
    connection: Connection,
    *,
    organization: str,
    actor: str,
    session: str,
    operation: str,
    outcome: Literal["allowed", "denied"],
    correlation_id: UUID,
    details: Mapping[str, object],
) -> None:
    if not connection.in_transaction():
        raise AuditWriteError("Audit requires an active transaction.")
    try:
        metadata = StaffAuditDetails.model_validate(details)
    except ValidationError:
        raise AuditWriteError("Invalid audit metadata.") from None
    payload = metadata.model_dump(mode="json", exclude_none=True)
    payload["correlation_id"] = str(correlation_id)
    connection.execute(
        text("""
            INSERT INTO staff_authorization.audit_event
                (organization_id, actor_id, session_id, operation, outcome, details)
            VALUES (:org, :actor, :session, :operation, :outcome, CAST(:details AS jsonb))
        """),
        {
            "org": organization,
            "actor": actor,
            "session": session,
            "operation": operation,
            "outcome": outcome,
            "details": dumps(payload),
        },
    )
