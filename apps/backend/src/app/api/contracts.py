"""Shared request and response models for the versioned REST API."""

from typing import Annotated, Literal, Self
from uuid import UUID

from fastapi import Query
from pydantic import BaseModel, ConfigDict, Field, computed_field, model_validator

CORRELATION_HEADER = "X-Correlation-ID"
SESSION_COOKIE_NAME = "__Host-program-session"
LOCAL_SESSION_SCHEME = "LocalSession"
PROBLEM_MEDIA_TYPE = "application/problem+json"
PROBLEM_SCHEMA = {"$ref": "#/components/schemas/ProblemDetails"}


class ValidationIssue(BaseModel):
    source: Literal["path", "query", "header", "cookie", "body", "request"]
    code: Literal["required", "invalid", "out_of_bounds", "unknown_field"]


class ProblemDetails(BaseModel):
    type: Literal["about:blank"]
    title: str
    status: Annotated[int, Field(ge=400, le=599)]
    detail: str
    correlation_id: UUID
    errors: list[ValidationIssue] | None = None


Cursor = Annotated[
    str, Field(min_length=1, max_length=512, pattern=r"^[A-Za-z0-9_-]+$")
]


class PageQuery(BaseModel):
    """Validate query bounds before a collection's scoped cursor is resolved."""

    model_config = ConfigDict(extra="forbid")

    limit: Annotated[int, Field(ge=1, le=100)] = 25
    cursor: Cursor | None = None


PageParameters = Annotated[PageQuery, Query()]


class PageInfo(BaseModel):
    """Collection responses include a next cursor, or null on the last page."""

    next_cursor: Cursor | None


class OperationAccepted(BaseModel):
    """Return after committing the operation record and durable work intent."""

    operation_id: UUID

    @computed_field
    @property
    def status_url(self) -> str:
        return f"/api/v1/operations/{self.operation_id}"


class OperationStatus(BaseModel):
    """Scope access before serializing status. Stop polling at terminal states."""

    operation_id: UUID
    state: Literal["queued", "running", "waiting", "succeeded", "failed", "cancelled"]
    cancellation_requested: bool
    reason_code: Literal["reconciliation_required"] | None = Field(
        default=None,
        description="Set while an uncertain effect waits for reconciliation.",
    )

    @model_validator(mode="after")
    def validate_reconciliation_state(self) -> Self:
        if self.reason_code == "reconciliation_required" and self.state != "waiting":
            raise ValueError("Uncertain effects must await reconciliation.")
        return self
