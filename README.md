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

Reuse pnpm 10.34.10 if it is available with the selected Node.js. On a
fresh setup, confirm `npm prefix --global` points to the active NVM
version, then install the pinned pnpm into that prefix:

```bash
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

The frontend can be packaged as `program-platform-web` using OpenNext
1.21.2 and Wrangler 4.177.0, pinned alongside Next.js 16.5.2. Use the
approved Node.js 24.24.0 and pnpm 10.34.10. From the repository root:

```bash
pnpm install --frozen-lockfile --ignore-scripts
pnpm --filter program-platform-web build:worker
pnpm --filter program-platform-web preview:worker
```

Open `http://127.0.0.1:8787` and stop the local preview with Ctrl+C. To
verify the deployable bundle after the same build, run:

```bash
pnpm --filter program-platform-web dry-run:worker
```

These commands use the local Workers runtime and dry-run bundling. The
regular Next.js and Docker Compose workflows use the standalone build.
The Worker uses only its bundled static assets and receives no database
credentials or backend address.

Before an authorized upload, verify the account remains on Workers Free
and approve a restricted HTTPS route with authentication. Both
`workers.dev` and version preview URLs are disabled in the committed
configuration. Keep direct backend ingress private. From a verified
revision, build and dry-run as above, then use
`pnpm --filter program-platform-web exec wrangler deploy` only with the
approved routing configuration and account. Verify authenticated and
unauthenticated requests, the deployed revision and rollback before
accepting the synthetic-only preview.

Workers Free allows 100,000 Worker invocations per day, 10 ms of CPU per
invocation, 128 MB of memory and a 64 MiB uncompressed bundle. Asset-only
requests are free, with up to 20,000 assets and 25 MiB per file. The local
dry run checks packaging and size. Check hosted CPU and startup separately.
[Workers limits](https://developers.cloudflare.com/workers/platform/limits/)
· [Static assets billing](https://developers.cloudflare.com/workers/static-assets/billing-and-limitations/)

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

Local development uses the existing Docker Compose stack. Evaluation of a
$0/month hosted development preview is approved for synthetic data only.
Hosting evaluation (M0-T06) remains open. For M0-T08, the owner reported
a successful Northflank backend deployment and Alembic revision `0001`.
Cloudflare frontend deployment is pending. Governed staging remains
blocked on a verified compliant topology.

Continuous integration (M0-T07) is verified. PR #1 passed all hosted
checks at `d28917f` after the lockfile update resolved
`GHSA-p9q2-3w37-w9wr`. [GitHub Actions run 52760050042](https://github.com/chykB/program-platform/actions/runs/52760050042).

No production release or learner enrollment has been authorized.