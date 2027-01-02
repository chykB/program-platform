"""Protect the existing authorization audit history and index its correlations."""

from alembic import op

revision = "0006"
down_revision = "0005"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute("""
        ALTER TABLE staff_authorization.audit_event
        ADD COLUMN correlation_id uuid GENERATED ALWAYS AS
            ((details ->> 'correlation_id')::uuid) STORED NOT NULL
    """)
    op.execute("""
        CREATE INDEX audit_event_scope_correlation
        ON staff_authorization.audit_event (organization_id, correlation_id)
    """)
    op.execute("REVOKE ALL ON TABLE staff_authorization.audit_event FROM PUBLIC")
    op.execute("""
        CREATE FUNCTION staff_authorization.reject_audit_rewrite() RETURNS trigger
        LANGUAGE plpgsql AS $$
        BEGIN
            RAISE EXCEPTION 'Authorization audit history is append-only.'
                USING ERRCODE = '42501';
        END
        $$
    """)
    op.execute("""
        REVOKE ALL ON FUNCTION staff_authorization.reject_audit_rewrite() FROM PUBLIC
    """)
    op.execute("""
        CREATE TRIGGER audit_event_append_only
        BEFORE UPDATE OR DELETE OR TRUNCATE ON staff_authorization.audit_event
        FOR EACH STATEMENT EXECUTE FUNCTION staff_authorization.reject_audit_rewrite()
    """)


def downgrade() -> None:
    op.execute("LOCK TABLE staff_authorization.audit_event IN ACCESS EXCLUSIVE MODE")
    op.execute("""
        DO $$
        BEGIN
            IF EXISTS (SELECT FROM staff_authorization.audit_event) THEN
                RAISE EXCEPTION 'Authorization audit history requires an approved recovery procedure.';
            END IF;
        END
        $$
    """)
    op.execute(
        "DROP TRIGGER audit_event_append_only ON staff_authorization.audit_event"
    )
    op.execute("DROP FUNCTION staff_authorization.reject_audit_rewrite()")
    op.execute("DROP INDEX staff_authorization.audit_event_scope_correlation")
    op.execute("ALTER TABLE staff_authorization.audit_event DROP COLUMN correlation_id")
