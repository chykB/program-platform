"""Store private, immutable policy configuration versions."""

from alembic import op

revision = "0008"
down_revision = "0007"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute("CREATE SCHEMA policy_configuration")
    op.execute("REVOKE ALL ON SCHEMA policy_configuration FROM PUBLIC")
    op.execute("""
        CREATE TABLE policy_configuration.version (
            policy_key text NOT NULL CHECK (policy_key ~ '^[a-z][a-z0-9-]{0,79}$'),
            version integer NOT NULL CHECK (version > 0),
            schema_version integer NOT NULL CHECK (schema_version > 0),
            applicability text NOT NULL CHECK (applicability ~ '^[a-z][a-z0-9_]{0,79}$'),
            proposed_effective_at timestamptz NOT NULL CHECK (isfinite(proposed_effective_at)),
            parameters jsonb NOT NULL CHECK (jsonb_typeof(parameters) = 'object'),
            PRIMARY KEY (policy_key, version)
        )
    """)
    op.execute("REVOKE ALL ON TABLE policy_configuration.version FROM PUBLIC")
    op.execute("""
        CREATE FUNCTION policy_configuration.reject_version_rewrite() RETURNS trigger
        LANGUAGE plpgsql AS $$
        BEGIN
            RAISE EXCEPTION 'Policy configuration versions are immutable.' USING ERRCODE = '42501';
        END
        $$
    """)
    op.execute(
        "REVOKE ALL ON FUNCTION policy_configuration.reject_version_rewrite() FROM PUBLIC"
    )
    op.execute("""
        CREATE TRIGGER policy_version_immutable
        BEFORE UPDATE OR DELETE OR TRUNCATE ON policy_configuration.version
        FOR EACH STATEMENT EXECUTE FUNCTION policy_configuration.reject_version_rewrite()
    """)


def downgrade() -> None:
    op.execute("LOCK TABLE policy_configuration.version IN ACCESS EXCLUSIVE MODE")
    op.execute("""
        DO $$
        BEGIN
            IF EXISTS (SELECT FROM policy_configuration.version) THEN
                RAISE EXCEPTION 'Policy configuration history requires an approved recovery procedure.';
            END IF;
        END
        $$
    """)
    op.execute("DROP TABLE policy_configuration.version")
    op.execute("DROP FUNCTION policy_configuration.reject_version_rewrite()")
    op.execute("DROP SCHEMA policy_configuration")
