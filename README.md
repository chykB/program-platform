# AI-Augmented Software Engineering Program

An AI-augmented software engineering educational program supported
by an AI-native learning and operations platform.

## Overview

The program develops software engineers capable of solving business
problems, designing reliable systems, building production-quality
software and applying AI effectively within engineering workflows.

It combines structured learning, practical assessments, simulated
business engagements, system design, professional development and
independent competency verification.

The educational program is the primary product. The platform
supports its delivery and operation.

## Program Objectives

- Develop strong software engineering foundations.
- Build full-stack software engineering competence.
- Develop system design and architectural judgment.
- Apply AI responsibly throughout the software development lifecycle.
- Solve realistic business and enterprise integration problems.
- Develop security, reliability and operational competence.
- Prepare learners for employment and entrepreneurship.

## Platform Scope

The planned platform supports:

- Marketing, admissions and enrollment.
- Curriculum management and learning delivery.
- Practical exercises and business simulations.
- Assessments and competency verification.
- AI-assisted instruction, mentorship and academic operations.
- Learner progress, intervention and support.
- Professional development and certification.
- Administrative and financial operations.

## Architecture

The platform follows a modular monolith architecture with explicit
domain boundaries, shared infrastructure and persistent background
processing.

AI capabilities operate through controlled execution workflows,
authorized context, validated outputs and defined approval boundaries.

Untrusted learner code executes through a separate, approved and
verified execution boundary.

See `docs/technical-design.md` for architectural details.

## Technology Stack

| Area | Technology |
|---|---|
| Frontend | Next.js, TypeScript |
| UI | Tailwind CSS, shadcn/ui |
| Server state | TanStack Query |
| Backend | Python, FastAPI, Pydantic |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Migrations | Alembic |
| API | REST, OpenAPI |
| Python dependencies | uv |
| JavaScript dependencies | pnpm |
| Backend testing | Pytest |
| Frontend testing | Vitest, React Testing Library |
| End-to-end testing | Playwright |
| Containerization | Docker, Docker Compose |
| CI/CD | GitHub Actions |

Additional libraries, infrastructure and external providers are
selected according to the approved Technical Design and applicable
implementation decision gates.

## Project Documentation

| Document | Version | Purpose |
|---|---|---|
| [Discovery and Feasibility](docs/discovery-and-feasibility.md) | 1.1 | Business direction and constraints |
| [Program Design](docs/program-design.md) | 1.1 | Academic structure and standards |
| [Product Requirements](docs/prd.md) | 1.3 | Functional and nonfunctional requirements |
| [Technical Design](docs/technical-design.md) | 1.3 | Architecture and technical decisions |
| [Implementation Plan](docs/implementation-plan.md) | 1.1 | Tasks, dependencies and acceptance criteria |
| [Requirements Traceability](docs/requirements-traceability.md) | 0.4 | Requirement mappings and verification evidence |
| [Agent Instructions](AGENTS.md) | - | Repository-specific development rules |
| [Development Skill](skills/software-implementation/SKILL.md) | - | Reusable implementation workflow |

## Repository Structure

The planned repository organization includes:

- `apps/web/`: Frontend application.
- `apps/backend/`: Backend application and domain services.
- `curriculum/`: Curriculum, assessments, simulations and engagements.
- `evaluations/`: AI capability evaluation materials.
- `docs/`: Project documentation, decisions and runbooks.
- `infrastructure/`: Infrastructure and deployment configuration.
- `skills/`: Reusable development skills.
- `.github/workflows/`: CI/CD workflows.

Directories and files are introduced as required during implementation.

## Development Environment

Open the repository in VS Code connected to WSL2 Ubuntu. Run the setup
commands from the repository root in the Ubuntu terminal.

| Tool | Version |
|---|---|
| Node.js | 24.24.0 LTS |
| pnpm | 10.34.10 |
| CPython | 3.12.3 |
| uv | 0.13.9 |

Use the existing NVM installation in the WSL project shell. Run
`nvm install 24.24.0 --skip-default-packages` if needed, then select
`nvm use 24.24.0` for that shell. Reuse pnpm 10.34.10 and uv 0.13.9.

Use `/usr/bin/python3` from Ubuntu 24.04. The approved Ubuntu build is
`3.12.3-1ubuntu0.18`, including Canonical's security backports.
`.python-version` pins the development interpreter to `3.12.3`, and
`apps/backend/pyproject.toml` declares the portable interpreter range
`>=3.12.3,<3.13`.

Install pnpm 10.34.10 under the Node.js 24.24.0 NVM prefix. If the
pinned pnpm is already installed in that prefix, reuse it. Otherwise,
select the pinned Node.js version and confirm the global npm prefix:

```bash
nvm use 24.24.0
test "$(npm prefix --global)" = "${NVM_BIN%/bin}" &&
  npm install --global --ignore-scripts --no-audit --no-fund pnpm@10.34.10
```

Confirm `node --version`, `pnpm --version` and `uv --version` match the
table.

```bash
uv --no-python-downloads sync --project apps/backend --python /usr/bin/python3 --locked
pnpm install --frozen-lockfile --ignore-scripts
```

The root pnpm workspace owns `apps/web` and the shared Pyright CLI.
The uv project in `apps/backend` owns the backend environment and Ruff.
`pnpm-lock.yaml` and `apps/backend/uv.lock` are the reproducible inputs
for setup. Application packages, test runners and service configuration
are introduced with their respective implementation tasks.

Use these commands to check workspace discovery, the Python lock and
the installed tooling:

```bash
pnpm --filter program-platform-web exec node -p 'require("./package.json").name'
pnpm exec pyright --version
uv --no-python-downloads lock --project apps/backend --python /usr/bin/python3 --check
apps/backend/.venv/bin/python --version
apps/backend/.venv/bin/ruff --version
```

Keep development, test, staging and production environments isolated.

### Frontend scaffold

Run the development server from the repository root after installing
the locked dependencies. Open `http://127.0.0.1:3000` to view the
development preview.

```bash
pnpm --filter program-platform-web dev --hostname 127.0.0.1
```

Run the frontend checks from the repository root:

```bash
pnpm --filter program-platform-web lint
pnpm --filter program-platform-web typecheck
pnpm --filter program-platform-web test
pnpm --filter program-platform-web build
```

### Cloudflare Workers development preview

`program-platform-web` is an owner-only preview for synthetic data. Its
Worker redirects plain HTTP to HTTPS before checking credentials or serving
any page or asset. The HTTP response is `307` without a Basic challenge.
This is temporary preview access control. Application authentication
and the governed-staging acceptance checks remain separate.

**Local setup.** Use Node.js 24.24.0 with pnpm 10.34.10 installed under that
NVM version. Use a disposable credential in the ignored `apps/web/.dev.vars`
file with owner-only permissions (`chmod 600`). Set `PREVIEW_BASIC_AUTH`
to a single `username:password` value. Use a nonempty username without a
colon and a nonempty password. Run from the repository root:

```bash
pnpm install --frozen-lockfile --ignore-scripts
pnpm --filter program-platform-web build:worker
pnpm --filter program-platform-web preview:worker
```

Open `https://127.0.0.1:8787` and use the disposable credential at the
browser prompt. Wrangler's local certificate is self-signed by default.
Keep OS trust settings as they are. For a local CLI check with the default
certificate, `curl -k -u '<local-username>' https://127.0.0.1:8787/` prompts
for the disposable password and should return the homepage. Limit `-k` to
this loopback preview. On HTTPS, missing or invalid credentials return
`401`. Stop the preview with Ctrl+C and remove the local credential fixture.
Ordinary Next.js development and Docker Compose use their existing commands.

```bash
pnpm --filter program-platform-web dry-run:worker
```

**Authorized deployment.** Confirm the existing `program-platform-web`
Worker and the account's Free plan. Use a verified revision. Keep
`workers.dev` and version preview URLs disabled while deploying and
verify that any route is HTTPS-only before enabling it. Review cache
rules for the preview hostname and ensure they bypass shared caching.
Build and dry-run first. Store a unique username and a high-entropy
password in the owner's password manager. The command below reads the
combined credential without echoing it and uploads it as a Worker secret
with the code. Use Bash in WSL with shell tracing disabled.

```bash
(
  set +x
  set -e
  umask 077
  secret_file=$(mktemp)
  trap 'rm -f -- "$secret_file"' EXIT
  test -t 0
  python3 -c '
import getpass
import json
import sys

credential = getpass.getpass("Preview username:password: ")
username, separator, password = credential.partition(":")
if not (username and separator and password):
    raise SystemExit("Enter a nonempty username and password.")
json.dump({"PREVIEW_BASIC_AUTH": credential}, sys.stdout)
' > "$secret_file"
  pnpm --filter program-platform-web exec wrangler deploy --secrets-file "$secret_file"
)
```

Only after owner approval, enable the chosen HTTPS hostname. First send
plain HTTP requests for `/` and a real static asset without credentials
or redirect following. Both should redirect to the same path over HTTPS
without a `WWW-Authenticate` header. Use HTTPS for all credential checks.
Verify missing or invalid credentials get `401` for both paths. Verify
authorized requests return `200` for both, `404` for a missing
route, and `Cache-Control: private, no-store`. Repeat unauthenticated requests
after authenticated requests to verify that authentication still gates
delivery after the cache is warm. Record internal asset cache hits separately.
Check that
alternate URLs remain disabled and record the deployed version.
Avoid verbose request logs, URL-embedded credentials, and request-header
capture. Keep backend ingress private and database credentials server-side.

**Rotation and removal.** For an authorized rotation, set a new credential
at the hidden prompt below. Wrangler immediately deploys a secret-only
version. Verify the previous credential returns `401` and the new one
passes. Keep rollback versions restricted. Disable the route before rolling
back to an older version that lacks the gate or uses a revoked secret.

```bash
pnpm --filter program-platform-web exec wrangler secret put PREVIEW_BASIC_AUTH
```

To retire the preview, first disable its HTTPS hostname and confirm
`workers.dev` and version URLs are disabled. Then remove the secret as
an authorized action. Wrangler deploys the removal immediately. The gate
continues to deny requests until a credential is configured again.

```bash
pnpm --filter program-platform-web exec wrangler secret delete PREVIEW_BASIC_AUTH
```

Workers Free allows 100,000 invocations per day, 10 ms CPU per invocation,
128 MB memory and a 64 MiB uncompressed bundle. Because the Worker runs
first, asset requests and rejected requests count toward the invocation
quota. Check hosted CPU and startup separately from the local dry run.
[Workers limits](https://developers.cloudflare.com/workers/platform/limits/)
· [Worker secrets](https://developers.cloudflare.com/workers/configuration/secrets/)

### Backend scaffold

After installing the locked backend dependencies, start the API from the
repository root with an explicit environment:

```bash
PROGRAM_PLATFORM_ENVIRONMENT=development uv run --project apps/backend --no-sync \
  uvicorn app.main:create_app --factory --app-dir apps/backend/src --host 127.0.0.1
```

`PROGRAM_PLATFORM_ENVIRONMENT` accepts `development`, `test`, `staging`
and `production`. Set `PROGRAM_PLATFORM_DATABASE_URL` to the runtime
PostgreSQL URL before startup. For local development, the OpenAPI document
is at `http://127.0.0.1:8000/openapi.json`. Liveness checks the HTTP process.
Readiness also requires a successful PostgreSQL query.

Run the backend checks from the repository root:

```bash
uv run --project apps/backend --no-sync ruff check apps/backend
uv run --project apps/backend --no-sync ruff format --check apps/backend
pnpm exec pyright --project apps/backend --pythonpath apps/backend/.venv/bin/python
uv run --project apps/backend --no-sync pytest apps/backend/tests
```

### Shared API contracts

FastAPI OpenAPI supplies the frontend types. Regenerate them from the
repository root after changing an API contract. CI runs the check command
and fails if the generated file is stale. Neither command connects to a database.

```bash
PYTHONPATH=apps/backend/src uv run --project apps/backend --no-sync python -m app.api.export_types
PYTHONPATH=apps/backend/src uv run --project apps/backend --no-sync python -m app.api.export_types --check
```

FastAPI assigns `X-Correlation-ID` per request. Problem responses include
that identifier and safe recovery details. Shared pagination accepts an
opaque cursor and a limit from 1 to 100, with a default of 25. Collection
handlers must enforce the caller's scope and bind cursors to their query.

The local OpenAPI `x-async-operation-contracts` extension defines the
future HTTP 202 acknowledgement, scoped status polling and explicit
cancellation command. The M2 workflow and domain tasks own those routes
and persistence. Acknowledge only after durable write and task or outbox
registration. Repeat a command with the same actor, command, resource,
key and payload to retrieve its authorized prior result. A changed
payload using the same key conflicts. Poll at a bounded rate, stop after
success, failure or confirmed cancellation, and wait for reconciliation
when an external outcome is uncertain. A cancellation acknowledgement
records a request. The status changes to cancelled only after safe
confirmation. A completed effect cannot be cancelled.

### PostgreSQL and migrations

Use a dedicated local development database and supply its runtime URL as
`PROGRAM_PLATFORM_DATABASE_URL`. Use URLs of the form
`postgresql+psycopg://user:password@127.0.0.1:5432/database` and keep real
credentials in the shell environment or an approved secret store.

Set `PROGRAM_PLATFORM_MIGRATION_DATABASE_URL` separately using credentials
authorized for migrations on the intended database. Run migrations as an
explicit step from the repository root:

```bash
uv run --project apps/backend --no-sync alembic -c apps/backend/alembic.ini upgrade head
uv run --project apps/backend --no-sync alembic -c apps/backend/alembic.ini current
```

The initial revision establishes Alembic history before application tables
are introduced. The PostgreSQL integration test starts a private, temporary
cluster using the installed PostgreSQL 16 server tools. It uses its own
socket, databases and roles. Set `PROGRAM_PLATFORM_TEST_PG_BIN` if the tools
are installed outside `/usr/lib/postgresql/16/bin`.

```bash
uv run --project apps/backend --no-sync pytest apps/backend/tests/test_postgres.py
```

### Local application session verification

M1-T01B adds the Better Auth identity schema and the read-only session check
at `GET /api/v1/session`. Run it only with synthetic accounts against an
isolated local PostgreSQL database. After applying Alembic revision `0002`,
grant a dedicated web auth role `CONNECT` on the test database, `USAGE` on
schema `auth`, and `SELECT`, `INSERT`, `UPDATE` and `DELETE` on its tables.
Keep that role separate from the API runtime and migration roles.

Set `PROGRAM_PLATFORM_ENVIRONMENT` to `development` or `test`. Set
`PROGRAM_PLATFORM_WEB_ORIGIN` to the exact HTTPS loopback origin with its
port, and supply the same `PROGRAM_PLATFORM_AUTH_SERVICE_SECRET` to Next.js
and FastAPI. Generate that secret and the separate Next.js
`BETTER_AUTH_SECRET` with independent `openssl rand -hex 32` calls. Give only
Next.js `PROGRAM_PLATFORM_AUTH_DATABASE_URL` for the dedicated auth role and
`PROGRAM_PLATFORM_API_ORIGIN` for the loopback API. Use a certificate trusted
only by the local test clients, including FastAPI's verifier. Keep all
credentials in the runtime environment.

M1-T02 adds local accounts at `/accountBT and upgrades the identity schema to
revision BT0003BT. Reapply the auth-runtime table grants after the migration.
Use synthetic `.testBT addresses. Email goes to an in-process test sink with
no public mailbox endpoint. The integration tests consume messages in memory
and confirm links through the same POST boundary used by the account form.
Set BTPROGRAM_PLATFORM_ACCOUNT_TEST_DATABASE_URLBT to the dedicated auth role's
loopback URL for a new, migrated disposable database to run the PostgreSQL
cases with BTpnpm --filter program-platform-web testBT.
The standard Compose workflow and Cloudflare preview start without
application authentication configuration. See the
[authentication ADR](docs/adr/0002-m1-t01a-authentication-contract.md).

### Local Docker Compose

Use the existing Linux Docker engine and Compose from the repository root.
On Windows, use `docker.exe compose` in PowerShell if the Docker CLI is
available there. Copy `.env.example` to the ignored `.env` file (use `cp`
in Bash or `Copy-Item` in PowerShell) and fill the three password fields
with distinct random hexadecimal values. These settings are for local
development. Keep `.env` out of version control.

```bash
docker compose up --build --wait
docker compose run --rm migrate
```

Open the web app at `http://127.0.0.1:3000` and check API readiness at
`http://127.0.0.1:8000/health/ready`. Set the ports in `.env` if either
default is in use. PostgreSQL is reachable on the Compose network. Its
credentials are initialized when the project volume is first created.
Keep the same credentials when reusing the volume. The API uses a
dedicated runtime role, and the separate migration command uses a schema
owner role.

Run `docker compose down` to stop the stack and preserve its data. Use a
distinct Compose project name (`-p`) and separate local credentials and
ports for disposable verification.

## Development Workflow

Development follows the approved Implementation Plan.

Each authorized task includes requirement reconciliation,
implementation, verification and review.

Milestones require applicable CI checks, staging deployment,
deployed verification and owner approval before closure.

Contributors and coding agents must follow `AGENTS.md` and the
applicable development skill.

### Continuous integration

The [CI workflow](.github/workflows/ci.yml) runs on pull requests to `main`
and pushes to `main`. It installs from both lockfiles, runs the existing
lint, type, test and build checks, and scans both lockfiles for known
vulnerabilities. Backend integration tests create a disposable
PostgreSQL 16 cluster with synthetic data and a private Unix socket.
The workflow uses one standard Ubuntu runner and requests read-only
repository access. It uses no deployment credentials, caches or uploaded
artifacts.

Before running CI, verify the repository owner's GitHub Actions allowance
and ensure usage stops before any charge. GitHub blocks usage
after the allowance if the account has no valid payment method. If a
payment method is on file, check current usage and verify a $0 Actions
budget covers this repository with **Stop usage when budget limit is
reached** enabled. The budget applies from its creation date.
In **Settings → Actions → General**, enable the workflow's four SHA-pinned
actions, use read-only workflow permissions and leave write tokens and
secrets disabled for fork workflows. Keep the runner on standard Ubuntu.
Review the **Quality and security checks** job on each pull request.

## Security and Academic Integrity

The platform must protect learner information, assessment evidence,
credentials and operational records.

Academic decisions must remain attributable to approved standards,
verified evidence and applicable human authorization.

AI capabilities must operate within defined permissions and must
not bypass security controls or academic requirements.

Security and academic integrity requirements are established in
the governing project documents.

## Project Status

M0-T01 through M0-T05 are complete. The approved MVP requires a complete
web learning experience without an external AI account or paid subscription
and the full pilot learning cycle in at least one verified external AI
interface. External use remains optional for individual learners.

Local development uses Docker Compose. The owner approves continued
development on the owner-only, synthetic-data hosted preview under the
strict $0/month hosting constraint.

- **Northflank.** The owner verified API revision `37f34b8` and PostgreSQL 16
  with private networking, TLS and separate runtime and migration roles.
  Alembic is at `0001` (head), liveness and readiness passed, and the API and
  database display Free plan badges.
- **Cloudflare.** The owner verified Worker version
  `38e58ff1-05d1-473e-8208-e877b742bf6a` on a Free account without a payment
  method or Zero Trust subscription. HTTP returned `307` to HTTPS without
  an authentication challenge. Authorized homepage and CSS requests returned
  `200`, and an authorized missing route returned `404`. Unauthorized homepage
  and CSS requests returned `401` even after authorized requests. Previous and
  current version URLs returned `404`. All tested protected responses included
  `Cache-Control: private, no-store`. CSS showed an internal cache `HIT` while
  unauthorized access remained blocked.
- **Workers CPU risk.** Deployment startup was 81 ms. The hosted sample had
  19 invocations and 0% errors, with CPU P50 of 1.4 ms and P90/P99 of 82 ms.
  A separate observation showed P99 of 345 ms. Free-plan CPU compatibility
  remains unverified against the documented 10 ms per-request limit. Reassess
  with representative traffic as functionality grows.
  [Workers CPU limits](https://developers.cloudflare.com/workers/platform/limits/#cpu-time).

Continuous integration (M0-T07) is verified. PR #1 passed all hosted
checks at `d28917f` after the lockfile update resolved
`GHSA-p9q2-3w37-w9wr`. The owner also verified that PR #5 passed all quality
and security checks before merge at `3478642`.
[PR #1 workflow run](https://github.com/chykB/program-platform/actions/runs/52760050042)
· [PR #5](https://github.com/chykB/program-platform/pull/5).

The [hosting ADR](docs/adr/0001-m0-t06-hosting-topology.md) preserves the
historical provider evaluation. Oracle remains rejected, and Render and Neon
were earlier candidates. Direct API origin denial and full billing safeguards
remain open preview checks. Governed M0-T06 and M0-T08 remain open pending verified
infrastructure-level ingress restrictions, governed-environment isolation and
private PostgreSQL access, monitoring, protected off-provider backups and
recovery, a tested rollback, and governed-staging deployment and verification.
M0 closure requires explicit owner approval. M1-T01A, the local authentication
and delegated identity design decision, is the next eligible task subject to
its own authorization. M1-T01B requires an approved identity contract.

No production release or learner enrollment has been authorized.