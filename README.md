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

The primary development environment uses WSL2 Ubuntu on Windows
with VS Code.

Development, test, staging and production environments must remain
appropriately isolated.

Local setup instructions, environment variables, database configuration
and application commands will be documented during M0.

## Development Workflow

Development follows the approved Implementation Plan.

Each authorized task includes requirement reconciliation,
implementation, verification and review.

Milestones require applicable CI checks, staging deployment,
deployed verification and owner approval before closure.

Contributors and coding agents must follow `AGENTS.md` and the
applicable development skill.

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

Pre-implementation.

Discovery, program design, product requirements, technical design,
implementation planning and the revised requirements traceability
register have received owner approval.

Preliminary baseline reconciliation is complete, and the owner has
approved all 39 P+ pilot boundaries. M0-T01 is ready for its own
task authorization.

Detailed technical contracts and verification cases are resolved
before their dependent implementation tasks.

The documentation repository has been initialized.

Application implementation begins with M0, covering application
scaffolding, database configuration, containerization, CI/CD and
initial staging deployment.

No production release or learner enrollment has been authorized.