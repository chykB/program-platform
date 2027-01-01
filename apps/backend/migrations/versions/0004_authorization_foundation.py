"""Store explicit staff assignments and their authorization decisions."""

from alembic import op

revision = "0004"
down_revision = "0003"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute("CREATE SCHEMA staff_authorization")
    op.execute("REVOKE ALL ON SCHEMA staff_authorization FROM PUBLIC")
    op.execute("""
        CREATE TABLE staff_authorization.organization (
            id text PRIMARY KEY,
            initial_owner_id text NOT NULL REFERENCES auth."user" (id),
            bootstrap_authorization_ref text NOT NULL UNIQUE,
            bootstrap_operator_id text NOT NULL,
            bootstrap_ready boolean NOT NULL DEFAULT false,
            bootstrapped_at timestamptz
        )
    """)
    op.execute("""
        CREATE TABLE staff_authorization.membership (
            organization_id text NOT NULL REFERENCES staff_authorization.organization (id),
            account_id text NOT NULL REFERENCES auth."user" (id),
            active boolean NOT NULL DEFAULT true,
            PRIMARY KEY (organization_id, account_id)
        )
    """)
    op.execute("""
        CREATE TABLE staff_authorization.scope_policy (
            organization_id text NOT NULL REFERENCES staff_authorization.organization (id),
            role text NOT NULL CHECK (role IN (
                'academic_administrator', 'content_author', 'academic_reviewer',
                'assessor', 'learner_support_officer', 'operations_officer',
                'technical_administrator'
            )),
            scope text NOT NULL CHECK (
                scope ~ '^[[:alnum:]_.-]+:[[:alnum:]_.-]+:[[:alnum:]_.-]+$'
            ),
            policy_version text NOT NULL,
            classification text NOT NULL DEFAULT 'high_privilege'
                CHECK (classification IN ('ordinary', 'high_privilege')),
            active boolean NOT NULL DEFAULT false,
            operations text[] NOT NULL,
            PRIMARY KEY (organization_id, role, scope),
            CHECK (classification = 'high_privilege' OR
                role NOT IN ('academic_administrator', 'technical_administrator'))
        )
    """)
    op.execute("""
        CREATE TABLE staff_authorization.grant_request (
            id uuid PRIMARY KEY,
            organization_id text NOT NULL REFERENCES staff_authorization.organization (id),
            account_id text NOT NULL,
            role text NOT NULL,
            scope text NOT NULL,
            policy_version text NOT NULL,
            requester_id text NOT NULL REFERENCES auth."user" (id),
            owner_assignment_id uuid NOT NULL,
            requester_security_version bigint NOT NULL,
            target_security_version bigint NOT NULL,
            state text NOT NULL CHECK (
                state IN ('pending', 'approved', 'rejected', 'cancelled', 'executed')
            ),
            version integer NOT NULL DEFAULT 1 CHECK (version > 0),
            approver_id text REFERENCES auth."user" (id),
            approval_expires_at timestamptz,
            created_at timestamptz NOT NULL DEFAULT clock_timestamp(),
            FOREIGN KEY (organization_id, account_id)
                REFERENCES staff_authorization.membership (organization_id, account_id),
            FOREIGN KEY (organization_id, role, scope)
                REFERENCES staff_authorization.scope_policy (organization_id, role, scope),
            CHECK (requester_id <> account_id),
            CHECK ((approver_id IS NULL) = (approval_expires_at IS NULL)),
            CHECK (state NOT IN ('approved', 'executed') OR approver_id IS NOT NULL),
            CHECK (approver_id IS NULL OR approver_id <> account_id)
        )
    """)
    op.execute("""
        CREATE TABLE staff_authorization.assignment (
            id uuid PRIMARY KEY,
            organization_id text NOT NULL REFERENCES staff_authorization.organization (id),
            account_id text NOT NULL,
            role text NOT NULL,
            scope text NOT NULL,
            policy_version text NOT NULL,
            request_id uuid UNIQUE REFERENCES staff_authorization.grant_request (id),
            granted_at timestamptz NOT NULL DEFAULT clock_timestamp(),
            revoked_at timestamptz,
            version integer NOT NULL DEFAULT 1 CHECK (version > 0),
            FOREIGN KEY (organization_id, account_id)
                REFERENCES staff_authorization.membership (organization_id, account_id),
            CHECK (
                (role = 'organization_owner' AND request_id IS NULL
                    AND scope = 'organization:' || organization_id
                    AND revoked_at IS NULL)
                OR (role <> 'organization_owner' AND request_id IS NOT NULL)
            )
        )
    """)
    op.execute("""
        ALTER TABLE staff_authorization.grant_request ADD CONSTRAINT grant_owner_assignment_fk
        FOREIGN KEY (owner_assignment_id) REFERENCES staff_authorization.assignment (id)
    """)
    op.execute("""
        CREATE UNIQUE INDEX one_owner_per_organization
        ON staff_authorization.assignment (organization_id) WHERE role = 'organization_owner'
    """)
    op.execute("""
        CREATE UNIQUE INDEX active_staff_assignment
        ON staff_authorization.assignment (organization_id, account_id, role, scope)
        WHERE revoked_at IS NULL
    """)
    op.execute("""
        CREATE UNIQUE INDEX open_staff_grant
        ON staff_authorization.grant_request (organization_id, account_id, role, scope)
        WHERE state IN ('pending', 'approved')
    """)
    op.execute("""
        CREATE TABLE staff_authorization.audit_event (
            id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
            occurred_at timestamptz NOT NULL DEFAULT clock_timestamp(),
            organization_id text NOT NULL,
            actor_id text NOT NULL,
            session_id text NOT NULL,
            operation text NOT NULL,
            outcome text NOT NULL CHECK (outcome IN ('allowed', 'denied')),
            details jsonb NOT NULL
        )
    """)


def downgrade() -> None:
    op.execute("""
        LOCK TABLE staff_authorization.audit_event, staff_authorization.assignment,
            staff_authorization.grant_request, staff_authorization.organization IN ACCESS EXCLUSIVE MODE
    """)
    op.execute("""
        DO $$
        BEGIN
            IF EXISTS (SELECT FROM staff_authorization.audit_event)
                OR EXISTS (SELECT FROM staff_authorization.assignment)
                OR EXISTS (SELECT FROM staff_authorization.grant_request)
                OR EXISTS (SELECT FROM staff_authorization.organization)
            THEN
                RAISE EXCEPTION 'Authorization history requires an approved recovery procedure.';
            END IF;
        END
        $$;
    """)
    op.execute("DROP TABLE staff_authorization.audit_event")
    op.execute("""
        ALTER TABLE staff_authorization.grant_request DROP CONSTRAINT grant_owner_assignment_fk
    """)
    op.execute(
        "DROP TABLE staff_authorization.assignment, staff_authorization.grant_request"
    )
    op.execute("""
        DROP TABLE staff_authorization.scope_policy, staff_authorization.membership,
            staff_authorization.organization
    """)
    op.execute("DROP SCHEMA staff_authorization")
