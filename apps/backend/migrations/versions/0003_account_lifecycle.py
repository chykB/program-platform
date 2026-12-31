"""Add single-use account actions, rate budgets and suspension revocation."""

from alembic import op

revision = "0003"
down_revision = "0002"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute(
        'ALTER TABLE auth."user" ADD COLUMN security_version bigint NOT NULL DEFAULT 0'
    )
    op.execute("""
        CREATE TABLE auth.lifecycle_link (
            account_id text NOT NULL REFERENCES auth."user" (id) ON DELETE CASCADE,
            kind text NOT NULL CHECK (kind IN ('verify', 'reset', 'change-email')),
            digest text NOT NULL UNIQUE,
            destination text NOT NULL,
            security_version bigint NOT NULL,
            expires_at timestamptz NOT NULL,
            PRIMARY KEY (account_id, kind)
        )
    """)
    op.execute("""
        CREATE TABLE auth.rate_budget (
            key text PRIMARY KEY,
            expires_at timestamptz NOT NULL,
            attempts integer NOT NULL CHECK (attempts >= 0)
        )
    """)
    op.execute("CREATE INDEX rate_budget_expiry_idx ON auth.rate_budget (expires_at)")
    op.execute("""
        CREATE FUNCTION auth.restrict_account() RETURNS trigger
        LANGUAGE plpgsql AS $$
        BEGIN
            NEW.security_version := OLD.security_version + 1;
            DELETE FROM auth.session WHERE "userId" = OLD.id;
            DELETE FROM auth.lifecycle_link WHERE account_id = OLD.id;
            RETURN NEW;
        END;
        $$
    """)
    op.execute("""
        CREATE TRIGGER revoke_on_restriction
        BEFORE UPDATE OF active ON auth."user"
        FOR EACH ROW WHEN (OLD.active IS DISTINCT FROM NEW.active)
        EXECUTE FUNCTION auth.restrict_account()
    """)


def downgrade() -> None:
    op.execute("LOCK TABLE auth.lifecycle_link IN ACCESS EXCLUSIVE MODE")
    op.execute("""
        DO $$
        BEGIN
            IF EXISTS (SELECT FROM auth.lifecycle_link WHERE expires_at > now()) THEN
                RAISE EXCEPTION 'Unexpired account links require an approved recovery procedure.';
            END IF;
        END
        $$;
    """)
    op.execute('DROP TRIGGER revoke_on_restriction ON auth."user"')
    op.execute("DROP FUNCTION auth.restrict_account()")
    op.execute("DROP TABLE auth.rate_budget, auth.lifecycle_link")
    op.execute('ALTER TABLE auth."user" DROP COLUMN security_version')
