"""Add Better Auth credential and session tables."""

from alembic import op

revision = "0002"
down_revision = "0001"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute("CREATE SCHEMA auth")
    op.execute("REVOKE ALL ON SCHEMA auth FROM PUBLIC")
    op.execute("""
        CREATE TABLE auth."user" (
            id text PRIMARY KEY,
            name text NOT NULL,
            email text NOT NULL UNIQUE,
            "emailVerified" boolean NOT NULL,
            image text,
            "createdAt" timestamptz DEFAULT CURRENT_TIMESTAMP NOT NULL,
            "updatedAt" timestamptz DEFAULT CURRENT_TIMESTAMP NOT NULL,
            active boolean DEFAULT true NOT NULL
        )
    """)
    op.execute("""
        CREATE TABLE auth.session (
            id text PRIMARY KEY,
            "expiresAt" timestamptz NOT NULL,
            token text NOT NULL UNIQUE,
            "createdAt" timestamptz DEFAULT CURRENT_TIMESTAMP NOT NULL,
            "updatedAt" timestamptz NOT NULL,
            "ipAddress" text,
            "userAgent" text,
            "userId" text NOT NULL REFERENCES auth."user" (id) ON DELETE CASCADE
        )
    """)
    op.execute("""
        CREATE TABLE auth.account (
            id text PRIMARY KEY,
            "accountId" text NOT NULL,
            "providerId" text NOT NULL,
            "userId" text NOT NULL REFERENCES auth."user" (id) ON DELETE CASCADE,
            "accessToken" text,
            "refreshToken" text,
            "idToken" text,
            "accessTokenExpiresAt" timestamptz,
            "refreshTokenExpiresAt" timestamptz,
            scope text,
            password text,
            "createdAt" timestamptz DEFAULT CURRENT_TIMESTAMP NOT NULL,
            "updatedAt" timestamptz NOT NULL
        )
    """)
    op.execute("""
        CREATE TABLE auth.verification (
            id text PRIMARY KEY,
            identifier text NOT NULL,
            value text NOT NULL,
            "expiresAt" timestamptz NOT NULL,
            "createdAt" timestamptz DEFAULT CURRENT_TIMESTAMP NOT NULL,
            "updatedAt" timestamptz DEFAULT CURRENT_TIMESTAMP NOT NULL
        )
    """)
    op.execute('CREATE INDEX "session_userId_idx" ON auth.session ("userId")')
    op.execute('CREATE INDEX "account_userId_idx" ON auth.account ("userId")')
    op.execute(
        "CREATE INDEX verification_identifier_idx ON auth.verification (identifier)"
    )


def downgrade() -> None:
    op.execute("""
        LOCK TABLE auth.verification, auth.account, auth.session, auth."user"
        IN ACCESS EXCLUSIVE MODE
    """)
    op.execute("""
        DO $$
        BEGIN
            IF EXISTS (SELECT FROM auth."user")
                OR EXISTS (SELECT FROM auth.account)
                OR EXISTS (SELECT FROM auth.session)
                OR EXISTS (SELECT FROM auth.verification)
            THEN
                RAISE EXCEPTION 'Identity schema contains data. Use an approved recovery procedure.';
            END IF;
        END
        $$;
    """)
    op.execute('DROP TABLE auth.verification, auth.account, auth.session, auth."user"')
    op.execute("DROP SCHEMA auth")
