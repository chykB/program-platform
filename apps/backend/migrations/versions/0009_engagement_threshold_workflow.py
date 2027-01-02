"""Record prospective engagement threshold changes and their bound approvals."""

from alembic import op

revision = "0009"
down_revision = "0008"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute("""
        CREATE TABLE policy_configuration.threshold_change (
            id uuid PRIMARY KEY,
            organization_id text NOT NULL REFERENCES staff_authorization.organization (id),
            policy_key text NOT NULL CHECK (policy_key = 'engagement-passing-threshold'),
            version integer NOT NULL,
            action text NOT NULL CHECK (action IN ('activate', 'restore')),
            effective_at timestamptz NOT NULL CHECK (isfinite(effective_at)),
            prior_change_id uuid,
            proposer_id text NOT NULL REFERENCES auth."user" (id),
            proposer_authority jsonb NOT NULL,
            proposed_at timestamptz NOT NULL,
            UNIQUE (organization_id, id),
            FOREIGN KEY (policy_key, version) REFERENCES policy_configuration.version (policy_key, version),
            FOREIGN KEY (organization_id, prior_change_id)
                REFERENCES policy_configuration.threshold_change (organization_id, id),
            CHECK (effective_at > proposed_at)
        )
    """)
    op.execute("""
        CREATE TABLE policy_configuration.threshold_decision (
            change_id uuid NOT NULL REFERENCES policy_configuration.threshold_change (id),
            stage text NOT NULL CHECK (stage IN ('academic_review', 'owner_approval', 'execution')),
            actor_id text NOT NULL REFERENCES auth."user" (id),
            authority jsonb NOT NULL,
            fingerprint text NOT NULL CHECK (fingerprint ~ '^[a-f0-9]{64}$'),
            decided_at timestamptz NOT NULL,
            expires_at timestamptz,
            PRIMARY KEY (change_id, stage),
            CHECK (
                (stage = 'execution' AND expires_at IS NULL) OR
                (stage <> 'execution' AND expires_at IS NOT NULL
                    AND expires_at = decided_at + interval '24 hours')
            )
        )
    """)
    op.execute("""
        CREATE INDEX threshold_timeline ON policy_configuration.threshold_change
        (organization_id, effective_at DESC)
    """)
    for table in ("threshold_change", "threshold_decision"):
        op.execute(f"REVOKE ALL ON TABLE policy_configuration.{table} FROM PUBLIC")
        op.execute(f"""
            CREATE TRIGGER threshold_history_immutable
            BEFORE UPDATE OR DELETE OR TRUNCATE ON policy_configuration.{table}
            FOR EACH STATEMENT EXECUTE FUNCTION policy_configuration.reject_version_rewrite()
        """)


def downgrade() -> None:
    op.execute("""
        LOCK TABLE policy_configuration.threshold_change, policy_configuration.threshold_decision
        IN ACCESS EXCLUSIVE MODE
    """)
    op.execute("""
        DO $$
        BEGIN
            IF EXISTS (SELECT FROM policy_configuration.threshold_change) THEN
                RAISE EXCEPTION 'Engagement threshold history requires an approved recovery procedure.';
            END IF;
        END
        $$
    """)
    op.execute("DROP TABLE policy_configuration.threshold_decision")
    op.execute("DROP TABLE policy_configuration.threshold_change")
