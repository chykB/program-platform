"""Store staff factors and assurance on the existing identity sessions."""

from alembic import op

revision = "0005"
down_revision = "0004"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute("""
        CREATE TABLE auth.staff_factor (
            account_id text PRIMARY KEY REFERENCES auth."user" (id) ON DELETE CASCADE,
            secret text,
            recovery_codes text,
            verified boolean NOT NULL DEFAULT false,
            recovering boolean NOT NULL DEFAULT false,
            last_step bigint NOT NULL DEFAULT -1,
            pending_session_id text,
            pending_secret text,
            pending_until timestamptz,
            CHECK (NOT (verified AND recovering)),
            CHECK (NOT (verified OR recovering) OR recovery_codes IS NOT NULL),
            CHECK (NOT verified OR secret IS NOT NULL),
            CHECK ((pending_session_id IS NULL) = (pending_secret IS NULL)
                AND (pending_session_id IS NULL) = (pending_until IS NULL))
        )
    """)
    op.execute("""
        ALTER TABLE auth.session
            ADD COLUMN recovery_only boolean NOT NULL DEFAULT false,
            ADD COLUMN staff_password_at timestamptz,
            ADD COLUMN staff_mfa_at timestamptz,
            ADD COLUMN staff_security_version bigint,
            ADD CONSTRAINT staff_session_assurance CHECK (
                ((staff_password_at IS NULL) = (staff_mfa_at IS NULL))
                AND ((staff_mfa_at IS NULL) = (staff_security_version IS NULL))
                AND (NOT recovery_only OR staff_mfa_at IS NULL)
            )
    """)


def downgrade() -> None:
    op.execute("LOCK TABLE auth.staff_factor, auth.session IN ACCESS EXCLUSIVE MODE")
    op.execute("""
        DO $$
        BEGIN
            IF EXISTS (SELECT FROM auth.staff_factor)
                OR EXISTS (SELECT FROM auth.session WHERE recovery_only OR staff_mfa_at IS NOT NULL)
            THEN
                RAISE EXCEPTION 'Staff factor history requires an approved recovery procedure.';
            END IF;
        END
        $$;
    """)
    op.execute("DROP TABLE auth.staff_factor")
    op.execute("""
        ALTER TABLE auth.session DROP CONSTRAINT staff_session_assurance,
            DROP COLUMN recovery_only, DROP COLUMN staff_password_at,
            DROP COLUMN staff_mfa_at, DROP COLUMN staff_security_version
    """)
