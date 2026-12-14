# AGENTS.md

## 1. Project Context

This project delivers an AI-augmented software engineering educational
program supported by an AI-native learning and operations platform.

The educational program is the primary product. The platform supports
learning, assessment, curriculum production and business operations.

Prioritize educational effectiveness, engineering correctness, academic
integrity, security, maintainability and affordability.

## 2. Governing Documents

Use the following approved documents:

- `docs/discovery-and-feasibility.md` (v1.1): Business direction and constraints.
- `docs/program-design.md` (v1.1): Academic structure and educational standards.
- `docs/prd.md` (v1.3): Product requirements.
- `docs/technical-design.md` (v1.3): Architecture and technical decisions.
- `docs/implementation-plan.md` (v1.1): Tasks, dependencies and acceptance criteria.
- `docs/requirements-traceability.md` (v0.4): Requirement mappings and evidence.

Read the sections relevant to the assigned task. Avoid unnecessarily
loading entire documents.

Read and follow `skills/software-implementation/SKILL.md`
before performing implementation work.

Do not silently resolve material conflicts between governing documents.
Report conflicts and obtain clarification before affected implementation.

## 3. Scope and Decision Authority

Implement only the authorized task or work package.

Inspect the existing implementation, confirm applicable requirements,
validate dependencies and establish acceptance criteria before making changes.

Resolve mandatory decision gates and architectural gaps before dependent
implementation.

Routine engineering decisions are permitted within approved requirements,
architecture and conventions.

Obtain approval before making material assumptions or decisions affecting
scope, architecture, security, academic standards, cost, data integrity
or user-facing requirements.

Reuse existing functionality and previously completed increments.

Do not introduce unrelated refactoring, formatting changes, dependency
upgrades, configuration changes or documentation rewrites.

Stop at the boundary of the authorized work package.

## 4. Engineering Standards

Follow the approved Technical Design and existing repository conventions.

Preserve the modular monolith architecture, domain boundaries and
separation of concerns.

Domain services own authoritative business and academic decisions.

Write clear, maintainable and appropriately typed code.

Validate external inputs and maintain explicit API contracts.

Enforce applicable business invariants through domain logic, database
constraints and transactions.

Handle relevant concurrency, idempotency, failure recovery and uncertain
external outcomes.

Use established libraries and existing abstractions where suitable.
Avoid speculative abstractions, unnecessary wrappers, duplicated logic
and premature optimization.

Keep persistent background processing independent of website traffic.

Maintain responsive, accessible interfaces with consistent components
and appropriate loading, empty, error and success states.

Use version-controlled Alembic migrations for database schema changes.
Verify applicable compatibility, migration behavior and data preservation.

Do not perform destructive migrations, database resets or direct
production schema modifications without explicit authorization.

## 5. Security and Privacy

Enforce authentication, resource-level authorization, applicable policies
and approval requirements independently on the backend.

Apply least privilege, secure defaults and data minimization.

Do not rely on frontend visibility or AI instructions as security
boundaries.

Protect credentials, personal information, assessment evidence, hidden
verification materials and operational records.

Never commit secrets or expose them through logs, client-side
configuration, AI context or test fixtures.

Use isolated environments and synthetic or appropriately authorized
test data. Never use production learner data for routine development
or automated testing.

Fail closed when authorization, integrity or required verification
cannot be established.

Untrusted learner code must execute outside trusted application
infrastructure through an approved and verified execution boundary.

Obtain applicable authorization before consequential external actions,
including real notifications, payments, persistent data deletion,
production record changes and external integration activation.

Use mocks, synthetic data or approved sandbox environments for
verification where appropriate.

## 6. Academic and AI Integrity

Follow the approved Program Design and applicable academic policies.

Keep activity completion, assessment results, verified competency,
academic progression and certification eligibility distinct.

Preserve academic standards, assistance modes, mandatory assessment
criteria, evidence provenance and human approval requirements.

Infrastructure failures must not be classified as academic failures.

Preserve historical academic records and applicable version references.

Verify technical examples, reference implementations and assessment
alignment before academic approval.

Distinguish simulated business outcomes from verified real-world outcomes.

Do not publish unapproved academic content.

Implement AI capabilities through the approved shared execution
infrastructure using approved, version-controlled capability contracts.

Preserve the information authority hierarchy defined in the Technical
Design. AI outputs, learner claims and unverified external information
must not override approved policies, verified records or academic
specifications.

Treat retrieved content and model outputs as untrusted inputs for
security purposes.

Enforce authorized context, validated outputs, controlled tools,
execution limits and applicable human approvals.

AI capabilities must not expand their own permissions, bypass domain
invariants or independently make unauthorized consequential decisions.

Do not activate AI capabilities before applicable evaluations,
budget controls and approvals are complete.

## 7. Development and Resource Constraints

The primary development environment is Windows with WSL2 Ubuntu
and VS Code.

Use the approved technology stack, uv for Python dependencies and
pnpm for JavaScript dependencies.

Maintain locked dependencies and reproducible configuration.

Introduce directories, dependencies and infrastructure only when
required by approved implementation.

Do not modify operating system settings or provision external
infrastructure without authorization.

Follow the approved free-first hosting strategy.

The maximum approved additional monthly operating budget is $10.
This is a limit, not a spending target.

Do not introduce paid services or increase financial commitments
without explicit approval.

Avoid unnecessary model calls, repeated context loading, redundant
verification and excessive implementation reports.

Do not compromise correctness, security, academic integrity or
required verification to reduce costs.

## 8. Verification and Traceability

Perform task-specific, risk-based verification according to the
Technical Design and Implementation Plan.

Cover applicable successful operations, failure conditions, business
invariants, authorization boundaries and recovery behavior.

Use actual PostgreSQL integration tests where database behavior
is material.

Run applicable linting, type checking, builds, migration checks,
academic QA and AI evaluations.

Run broader regression checks when changes affect shared components,
contracts, security boundaries or dependent functionality.

Do not repeat successful checks without relevant changes,
dependency effects or regression requirements.

Do not weaken tests or acceptance criteria to obtain passing results.

Report only verification results that were actually observed.
Explicitly report checks that could not be completed.

Owner approval of the traceability register does not establish
implementation completion or successful verification.

Before implementation begins, confirm preliminary requirement
coverage, task mappings, approved P+ boundaries and resolution
of material planning gaps.

Before each dependent task, validate applicable requirements,
unnumbered obligations, architectural coverage, detailed contracts,
dependencies and planned verification assertions.

Update affected register entries with confirmed design coverage,
validated task mappings, actual implementation status and
verification evidence.

Keep design coverage, task mapping, implementation and verification
status distinct.

Do not mark a requirement satisfied until all applicable conditions
have been verified.

## 9. Version Control and Deployment

Inspect repository status before modifying files.

Preserve existing user changes. Report conflicting or unexpected
changes before modifying affected files.

Keep changes focused and use meaningful, logically related commits.

Do not commit secrets, local environments or unnecessary generated
artifacts.

Local commits may be created when authorized by the assigned
implementation workflow.

Remote pushes and staging deployments require applicable authorization,
including awareness of deployment-triggering workflows.

Never perform destructive Git operations or rewrite history without
explicit authorization.

Establish staging deployment and CI/CD during M0.

Maintain appropriate isolation between development, test, staging
and production.

Follow approved deployment, migration, verification and recovery
procedures.

Production deployment requires explicit authorization.

Application deployment does not authorize public launch, learner
enrollment, academic publication, AI activation, commercial operations
or certification.

## 10. Completion and Reporting

Follow the applicable task acceptance criteria and definitions of
done in the Implementation Plan.

Distinguish task completion, milestone acceptance and release
authorization.

Milestone closure requires applicable CI checks, staging deployment,
deployed verification and explicit owner approval.

A milestone may close its approved release scope while progressive
portions of parent tasks remain outstanding.

Retain original task identifiers and record completed increments,
acceptance evidence and remaining scope.

Do not report partially completed increments as completed parent tasks.

Provide concise, evidence-based implementation reports using:

### Task
Task ID and title.

### Status
Completed / Blocked / Partially completed.

### Implemented
Actual changes made.

### Verification
Commands executed and actual results.

### Outstanding
Unresolved issues, remaining checks or None.

### Assumptions
Actual assumptions or None.

Do not repeat governing documents or reproduce entire source files
in implementation reports.

Distinguish completed work from proposed work.

When owner execution is required, provide the exact commands,
their purpose and expected results.

Wait for required execution evidence before reporting completion.