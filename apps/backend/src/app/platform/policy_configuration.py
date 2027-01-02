"""Internal validation and exact-version lookup for policy configuration records."""

from typing import Annotated, Literal

from pydantic import AwareDatetime, BaseModel, ConfigDict, Field
from sqlalchemy import Connection, text

ENGAGEMENT_THRESHOLD_V1 = 70


class PolicyVersionRef(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True, strict=True)

    policy_key: Literal["engagement-passing-threshold"]
    version: Annotated[int, Field(ge=1, le=2_147_483_647)]


class EngagementThresholdParameters(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True, strict=True)

    # Program Design §8 fixes this threshold. A new value needs a reviewed policy.
    minimum_overall_score_percent: Annotated[
        int, Field(ge=ENGAGEMENT_THRESHOLD_V1, le=ENGAGEMENT_THRESHOLD_V1)
    ]


class PolicyVersion(PolicyVersionRef):
    schema_version: Annotated[int, Field(ge=1, le=1)]
    applicability: Literal["engagement_assessment"]
    proposed_effective_at: AwareDatetime
    parameters: EngagementThresholdParameters


def find_policy_version(
    connection: Connection, reference: PolicyVersionRef
) -> PolicyVersion | None:
    """Read the exact internal record. Its proposed date conveys no authority."""
    row = (
        connection.execute(
            text("""
                SELECT policy_key, version, schema_version, applicability,
                    proposed_effective_at, parameters
                FROM policy_configuration.version
                WHERE policy_key=:policy_key AND version=:version
            """),
            {"policy_key": reference.policy_key, "version": reference.version},
        )
        .mappings()
        .one_or_none()
    )
    return PolicyVersion.model_validate(dict(row)) if row is not None else None
