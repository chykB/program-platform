"""Bind ordinary staff grant approvals to the reviewed request and authority."""

from alembic import op

revision = "0007"
down_revision = "0006"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute("CREATE SEQUENCE staff_authorization.approval_revision")
    op.execute("""
        CREATE FUNCTION staff_authorization.advance_approval_revision() RETURNS trigger
        LANGUAGE plpgsql AS $$
        BEGIN
            IF NEW IS DISTINCT FROM OLD THEN
                NEW.approval_revision := nextval('staff_authorization.approval_revision');
            END IF;
            RETURN NEW;
        END
        $$
    """)
    for table in ("membership", "scope_policy"):
        op.execute(f"""
            ALTER TABLE staff_authorization.{table} ADD COLUMN approval_revision bigint
            NOT NULL DEFAULT nextval('staff_authorization.approval_revision')
        """)
        op.execute(f"""
            CREATE TRIGGER advance_approval_revision BEFORE UPDATE ON staff_authorization.{table}
            FOR EACH ROW EXECUTE FUNCTION staff_authorization.advance_approval_revision()
        """)
    op.execute(
        "ALTER TABLE staff_authorization.grant_request ADD COLUMN approval_binding jsonb"
    )
    op.execute("""
        CREATE FUNCTION staff_authorization.protect_grant_approval() RETURNS trigger
        LANGUAGE plpgsql AS $$
        BEGIN
            IF TG_OP = 'DELETE' THEN
                IF OLD.approval_binding IS NOT NULL THEN
                    RAISE EXCEPTION 'Bound staff grant approval history is retained.' USING ERRCODE = '42501';
                END IF;
                RETURN OLD;
            END IF;
            IF OLD.approval_binding IS NOT NULL AND (
                NEW.approval_binding IS DISTINCT FROM OLD.approval_binding OR (
                    (NEW.state, NEW.version) IS DISTINCT FROM (OLD.state, OLD.version) AND NOT (
                        OLD.state = 'approved' AND NEW.state IN ('executed', 'cancelled')
                        AND NEW.version = OLD.version + 1
                    )
                )
            ) THEN
                RAISE EXCEPTION 'Bound staff grant approval cannot be rewritten or reopened.'
                    USING ERRCODE = '42501';
            END IF;
            RETURN NEW;
        END
        $$
    """)
    op.execute("""
        CREATE TRIGGER protect_grant_approval BEFORE UPDATE OR DELETE ON staff_authorization.grant_request
        FOR EACH ROW EXECUTE FUNCTION staff_authorization.protect_grant_approval()
    """)


def downgrade() -> None:
    op.execute("LOCK TABLE staff_authorization.grant_request IN ACCESS EXCLUSIVE MODE")
    op.execute("""
        DO $$
        BEGIN
            IF EXISTS (SELECT FROM staff_authorization.grant_request WHERE approval_binding IS NOT NULL) THEN
                RAISE EXCEPTION 'Bound staff grant approval history requires an approved recovery procedure.';
            END IF;
        END
        $$
    """)
    op.execute(
        "DROP TRIGGER protect_grant_approval ON staff_authorization.grant_request"
    )
    op.execute("DROP FUNCTION staff_authorization.protect_grant_approval()")
    op.execute(
        "ALTER TABLE staff_authorization.grant_request DROP COLUMN approval_binding"
    )
    for table in ("membership", "scope_policy"):
        op.execute(
            f"DROP TRIGGER advance_approval_revision ON staff_authorization.{table}"
        )
        op.execute(
            f"ALTER TABLE staff_authorization.{table} DROP COLUMN approval_revision"
        )
    op.execute("DROP FUNCTION staff_authorization.advance_approval_revision()")
    op.execute("DROP SEQUENCE staff_authorization.approval_revision")
