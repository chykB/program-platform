# Technical Design

**Version:** 1.3\
**Status:** Approved\
**Document:** `docs/technical-design.md`

## 1. Purpose, governing documents and constraints

This document defines the architecture, technical mechanisms, engineering boundaries and operational infrastructure for the AI-native educational program.

### 1.1 Governing documents

- `docs/discovery-and-feasibility.md` (v1.1): Business objectives and operating constraints.
- `docs/program-design.md` (v1.1): Academic structure, competencies, educational methodology and academic policies.
- `docs/prd.md`: Approved PRD v1.3, including release acceptance and decision gates.
- `docs/requirements-traceability.md`: Requirement mappings and verification coverage.

Academic and product requirements remain authoritative in their respective documents.

### 1.2 Architectural constraints

The platform must:

- Support educational delivery and organizational operations rather than function as a general-purpose SaaS product.
- Establish shared AI-native infrastructure from the beginning.
- Enforce business and academic rules deterministically.
- Preserve human authority over consequential decisions.
- Protect learner information and academic integrity.
- Support incremental implementation and evidence-based scaling.
- Operate within the approved additional monthly budget of $10.
- Support the approved free pilot before commercial expansion.

Technical feasibility will be evaluated through actual implementation, staging verification and controlled pilot operation rather than separate disposable projects.

Budget scope and enforcement are defined in Section 14. The architecture is approved direction, not demonstrated feasibility. Before a dependent task, record its approved requirements, decision gates and expected verification evidence. No agent may treat a conditional technology candidate as selected.

## 2. System architecture and technology stack

### 2.1 Architectural model

The platform will use a modular monolith with persistent event-driven workflow orchestration and provider-independent AI execution.

The frontend, backend API and background worker will operate as independently managed runtime processes.

The backend and worker share domain services and application code.

```mermaid
flowchart TD
    U[Visitors, learners and staff] --> WEB[Next.js application]
    WEB --> API[FastAPI application]
    API --> DOM[Business and academic domains]
    DOM --> DB[(PostgreSQL)]
    DOM --> OUT[Transactional outbox]
    OUT --> WF[Persistent workflow orchestration]
    WF --> WK[Background worker]
    WK --> DOM
    DOM --> AI[AI execution gateway]
    WK --> AI
    AI --> CTX[Context and knowledge services]
    CTX --> DB
    AI --> TOOLS[Controlled tools]
    TOOLS --> DOM
    AI --> MODELS[Approved AI providers]
    DOM --> INT[Integration adapters]
    INT --> EXT[External services]
    INT --> VERIFY[Trusted assessment coordinator]
    VERIFY --> EXEC[Isolated learner execution]
    DOM --> STORE[Private artifact storage]
```

PostgreSQL remains the authoritative source of application and workflow state.

External providers deliver specialized capabilities but do not independently determine authoritative academic or business outcomes.

### 2.2 Approved technology stack

| Layer                         | Technology                                                                   |
| ----------------------------- | ---------------------------------------------------------------------------- |
| Frontend                      | Next.js, React, TypeScript                                                   |
| Styling                       | Tailwind CSS, shadcn/ui                                                      |
| Server-state management       | TanStack Query                                                               |
| Forms                         | Native forms, React Hook Form and Zod where justified                        |
| Backend                       | Python, FastAPI                                                              |
| Validation and configuration  | Pydantic, Pydantic Settings                                                  |
| Database                      | PostgreSQL                                                                   |
| ORM                           | SQLAlchemy 2.x                                                               |
| Database migrations           | Alembic                                                                      |
| API contracts                 | REST, OpenAPI                                                                |
| Background processing         | PostgreSQL-backed task execution                                             |
| AI integration                | Direct provider SDKs behind a shared gateway                                 |
| Stateful AI reasoning         | Ordinary application control flow; LangGraph only after demonstrated need    |
| Knowledge retrieval           | Structured queries and lexical search; pgvector only after demonstrated need |
| Tool interoperability         | Typed internal tools and a thin MCP adapter for the approved learning interoperability scope  |
| Curriculum source             | Markdown, controlled MDX and structured manifests                            |
| Simulations                   | React and TypeScript                                                         |
| Python package management     | uv                                                                           |
| JavaScript package management | pnpm                                                                         |
| Local infrastructure          | Docker Compose                                                               |
| Version control               | Git and GitHub                                                               |
| CI/CD                         | GitHub Actions                                                               |
| Development assistance        | Codex                                                                        |

The educational technology stack remains separately defined in the program design.

### 2.3 Conditional technology selections

| Component                  | Initial candidate                                                     |
| -------------------------- | --------------------------------------------------------------------- |
| Authentication             | Better Auth                                                           |
| PostgreSQL task processing | Procrastinate                                                         |
| AI providers               | OpenAI, Gemini, Groq                                                  |
| Repository integration     | GitHub                                                                |
| Assessment execution       | GitHub-hosted Actions runners or suitable isolated execution provider |
| Frontend hosting           | Vercel, Cloudflare Workers or VPS                                     |
| Backend and worker hosting | Managed persistent compute or VPS                                     |
| Database hosting           | Neon or suitable PostgreSQL deployment                                |
| Object storage             | Cloudflare R2 or equivalent                                           |
| Transactional email        | Resend or equivalent                                                  |
| Commercial payments        | Paystack or Flutterwave                                               |
| Error monitoring           | Sentry or equivalent                                                  |

Candidates require verification of technical compatibility, security, privacy, usage conditions, reliability and cost before selection.

Bounded, approved nonproduction feasibility tasks may precede selection, including authentication, task processing, storage and isolated execution evaluations. Use a short, time-boxed compatibility and safety evaluation for each needed candidate. Record the selected component, alternatives rejected, version, provider terms, operational constraints, expected cost and test evidence in an approved ADR before dependent implementation. Use the existing modular monolith and one persistent worker; no separate agent deployment is required. The MCP adapter and one fully verified external learning integration are pilot dependencies under PRD FR-LWS-05. Individual clients and activation remain subject to verification under Section 4.6. LangGraph and pgvector remain conditional on demonstrated need. Ordinary typed functions and structured/lexical queries are the baseline. Do not install optional infrastructure merely because it appears in the stack table.

### 2.4 Architectural exclusions

The initial architecture does not require:

- Microservices, Kubernetes or distributed event streaming.
- Dedicated vector databases or knowledge graphs.
- General-purpose workflow builders.
- Custom authentication protocols.
- Proprietary cloud IDEs.
- Unrestricted autonomous agents.
- Multiple overlapping AI orchestration frameworks.
- Enterprise observability infrastructure.
- General-purpose visual content authoring systems.
- Complex infrastructure provisioning platforms.

These exclusions do not prevent later adoption when supported by demonstrated requirements.

## 3. Domain boundaries and data architecture

### 3.1 Business domains

| Domain                   | Ownership and principal records                                                                              |
| ------------------------ | ------------------------------------------------------------------------------------------------------------ |
| Identity and access      | Accounts, profiles, roles, permissions and assignments                                                       |
| Marketing                | Leads, inquiries, campaigns and communication consent                                                        |
| Admissions               | Applications, eligibility requirements, evidence and decisions                                               |
| Enrollment               | Enrollment agreements, lifecycle, access periods and restrictions                                            |
| Curriculum               | Programs, versions, phases, modules, objectives, content and publications                                    |
| Learning                 | Pathways, activities, progress and learning plans                                                            |
| Engineering engagements  | Engagement definitions, scenario versions, stakeholders, instances, simulations and decisions                |
| Assessment               | Specifications, rubrics, assignments, attempts, submissions, verification, evaluation and academic decisions |
| Competency               | Competency records, evidence, proficiency, progression gates and remediation                                 |
| Learner success          | Progress indicators, availability, interruptions, interventions and outcomes                                 |
| Support                  | Cases, messages, assignments and resolutions                                                                 |
| Finance                  | Tuition plans, agreements, obligations, transactions, allocations, refunds and reconciliation                |
| Professional development | Milestones, portfolio artifacts, case studies and professional reviews                                       |
| Certification            | Defense, graduation reviews, credentials and transcripts                                                     |
| Operations               | Operational tasks, incidents, risks, policies and configuration                                              |

These are logical ownership boundaries, not independently deployed services.

Domain services own authoritative decisions and enforce applicable invariants.

### 3.2 Shared platform capabilities

Shared infrastructure includes:

- Persistent workflows and scheduling.
- AI execution and capability registration.
- Context assembly and knowledge management.
- Tool execution and approvals.
- Authorization and audit.
- Notifications.
- Artifact storage.
- Resource accounting and budget enforcement.
- Privacy operations.
- Observability and evaluation.

Shared services coordinate execution without replacing domain ownership.

### 3.3 Domain communication

Modules communicate through typed application services, controlled read queries and domain events.

Direct cross-domain writes are prohibited outside explicitly coordinated application transactions.

Internal HTTP calls between modules are unnecessary.

Cross-domain reporting should initially use controlled queries rather than a separate analytics database.

### 3.4 Persistence

PostgreSQL provides authoritative relational persistence.

The database design must use appropriate foreign keys, uniqueness constraints, check constraints, indexes and transaction boundaries.

Additional conventions include:

- Stable opaque identifiers.
- UTC timestamps.
- Integer minor units and currency identifiers for financial amounts.
- Controlled JSONB for genuinely variable structured information.
- Explicit ownership and resource associations.
- Private object storage for large artifacts.
- Git repositories for authored curriculum and engineering source material.

Conceptual entities must not automatically become individual database tables.

The task contract in Section 17.2 must identify keys, ownership, foreign keys, uniqueness, checks, deletion behavior, transaction boundaries and required indexes. The following are minimum relational invariants, not a requirement to create every table at initialization:

| Record                              | Required invariant                                                                                                                                            |
| ----------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Account, staff assignment           | Unique canonical account identity; unique active responsibility per scope; revoke without deleting history                                                    |
| Application, admission decision     | Submitted version immutable; decision references that version and authorized human; stale decision rejected                                                   |
| Enrollment, restriction             | Unique enrollment opportunity per approved identity; activation time set once; independent restriction records; access evaluated from current records         |
| Curriculum, content, rubric, policy | Stable identity plus unique version; immutable approved version; references retained while required; atomic publication pointer                               |
| Activity, competency, prerequisite  | Activity completion distinct from achievement; verified achievement references authorized decision; prerequisite graph cycle validation before publication    |
| Attempt, submission, evidence       | Learner/assignment ownership enforced; unique accepted submission command; immutable evidence manifest and version references; later submissions are distinct |
| Verification run, academic decision | Unique run identity and attempt number; one accepted result per run; decisions append history; current outcome updated only by authorized transaction         |
| Engagement instance, scenario event | Learner ownership and pinned scenario version; unique event occurrence; optimistic version or row lock for transitions                                        |
| Approval, audit, outbox             | Action/version/conditions binding; one terminal decision per approval; append-oriented audit; unique event identity                                           |
| Intervention, notification          | Case deduplication key from policy; unique event/recipient/channel/purpose identity; delivery attempts separate                                               |
| Usage reservation                   | Unique operation identifier; atomic budget allocation; unsettled usage stays reserved                                                                         |
| Payment (C)                         | Unique provider/account/transaction reference; unique allocation command; minor units and currency; locked obligation balance; append reversals               |
| Credential (E)                      | Unique issuance identity and identifier; correction/revocation history; no duplicate issuance                                                                 |

Enforce same-owner relationships through scoped foreign keys or transactional validation where a relational constraint cannot express the rule. Test wrong-owner references and concurrent writes. An implementation task must specify the precise schema rather than infer missing product policy.

### 3.5 Independent state dimensions

Identity, admission, enrollment, financial obligations, access, academic progression and certification must remain independently represented.

Assessment execution state must remain separate from academic evaluation outcomes.

Financial restrictions must not erase academic history. Infrastructure failures must not become academic failures.

Exact state transitions and concurrency rules must be defined before implementing their respective domain operations.\
Learning activity completion, assessment scores, verified competency proficiency and progression eligibility must remain independently represented.

The competency domain owns authoritative competency updates and prerequisite evaluation.

Personalized pathways and AI-generated recommendations must be validated by deterministic eligibility checks against applicable curriculum versions, verified competencies, prerequisites, remaining requirements and published content availability before presentation or application. AI cannot unlock restricted activities. Completion estimates must disclose remaining workload, supporting assumptions and data limitations.

Prior competence may satisfy applicable requirements only through approved independent verification.

Remediation and reassessment must preserve access to unrelated activities and previously verified competencies.

Minimum command semantics (proposed technical contract, subject to approved governing policies):

| Dimension         | Required transitions and guard                                                                                                                                                                                     |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Application       | draft -> submitted -> approved/rejected or evidence requested; evidence request returns a new submitted version for human review; no automatic admission                                                           |
| Enrollment        | eligible -> active exactly once; deferral/withdrawal/extension/reinstatement only through approved commands; expiry is evaluated separately                                                                        |
| Access            | Effective permissions are the intersection of account, enrollment, time, financial and other restrictions; a cleared restriction cannot clear another                                                              |
| Submission        | draft -> accepted immutable manifest; subsequent attempt or amendment follows academic policy; verification status is separate                                                                                     |
| Verification      | queued -> running -> verified result / infrastructure failure / uncertain outcome; retries create separate execution attempts against the same immutable submission; no learner penalty for infrastructure failure |
| Academic decision | pending -> provisional or authorized final outcome; correction appends a decision and updates current reference atomically; mandatory failures cannot pass                                                         |
| Certification (E) | eligibility -> human approval -> issuance; correction and revocation append history; finance conditions separately evaluated                                                                                       |

The task-level state table must specify every legal source, command, guard, destination, responsible actor and failure/retry outcome. Undefined transitions fail closed. The approved academic and enrollment policies determine any remaining transition rules. Academic decision, competency and progression consistency is governed by Section 9.6; never serve stale eligibility for known-invalid evidence.

### 3.6 Versioning

Stable resource identity must remain distinct from resource version, publication and learner assignment.

Applicable curriculum, assessment, rubric, verification, simulation, engagement and policy versions must remain identifiable.

Published academic specifications must not be silently overwritten.

Compatible corrections require authorized publication and impact review. Material changes must preserve historical evidence and previously verified achievements.

### 3.7 Transactions and domain events

Consequential domain changes and associated events must be committed atomically using a transactional outbox.

External network calls must not remain inside open database transactions.

Events represent recorded facts, not authorization grants.

Event consumers must tolerate repeated delivery. Critical operations require database-backed duplicate protection and appropriate concurrency controls.

Representative events include:

```
application.submitted
admission.approved
enrollment.activated
activity.completed
assessment.submitted
verification.completed
assessment.decision_recorded
competency.updated
progression.gate_satisfied
intervention.requested
support.requested
content.published
payment.verified
approval.decided
credential.issued
```

Event schemas and versioning will be established incrementally.

For consequential commands, scope an idempotency key to actor or trusted source, command and resource. Store a canonical request fingerprint and result reference in the same transaction as the domain change, audit and outbox event. Same key and payload returns the recorded result; conflicting payload returns 409. Reauthorize any result disclosure. Use unique constraints plus row locks or conditional version updates for conflicting commands; catch uniqueness races and return the existing result or explicit conflict. Do not rely on a preliminary existence query. Consumer effect and processed-event marker commit atomically. Outbox dispatch is at-least-once; a crash after dispatch may redeliver. Keep external calls outside transactions, persist intent before calling, and reconcile an unknown external outcome before repeating a consequential effect.

### 3.8 Policy and configuration management

Academic and operational policies must have stable identifiers, versions, approval records, effective dates and applicability conditions.

Configurable parameters must use explicit schemas and validation rules.

Invalid or conflicting configurations must be rejected before activation.

Consequential decisions must retain references to their applicable policy and configuration versions.

Configuration changes require authorization according to their impact.

Recovery to a previous valid configuration must account for compatibility with existing records and active workflows.

A general-purpose business rules engine is not required.

## 4. APIs and application interfaces

### 4.1 API architecture

FastAPI will expose versioned REST APIs under `/api/v1`.

OpenAPI will provide the application contract.

API conventions include:

- Explicit request and response schemas.
- Server-side validation and authorization.
- Opaque resource identifiers.
- Bounded pagination.
- Explicit supported filters and sorting.
- Consistent problem-details error responses.
- Correlation identifiers.
- Idempotency controls for applicable commands.
- Purpose-specific response representations.

Consequential operations should use explicit command endpoints rather than unrestricted status updates.

Illustrative endpoints include:

```
GET  /api/v1/me
POST /api/v1/applications
POST /api/v1/applications/{id}/submit
POST /api/v1/applications/{id}/decisions

GET  /api/v1/learning/workspace
GET  /api/v1/learning/pathway
GET  /api/v1/competencies/me

POST /api/v1/assessment-assignments/{id}/attempts
POST /api/v1/assessment-attempts/{id}/submit

POST /api/v1/assistance/sessions
GET  /api/v1/operations/{id}

GET  /api/v1/admin/review-queues
POST /api/v1/admin/approvals/{id}/decisions
```

These examples establish conventions rather than a complete endpoint specification.

Generated TypeScript contracts should be derived from OpenAPI. The selected generation mechanism must support contract consistency checks in CI.

Before implementation of a domain, specify its complete endpoint inventory and OpenAPI request, response, ownership, status, error and idempotency contracts for applicable actions, including drafts, decisions, history and recovery. Minimum pilot route families: public information/leads/inquiries/consent; applications/baseline/evidence/decisions; enrollment/onboarding/access; pathway/content/progress; simulations/engagements; assessments/drafts/submissions/evidence/verification/decisions/appeals; competencies/remediation; support/interventions/notifications/preferences; administrative content/versions/publication/approvals, roles, policies, reports and incidents; privacy requests; scoped operations status. Graduate and payment routes are deferred to their release. This inventory names existing requirements, not new product features. Use 401 for unauthenticated, 403 or consistently scoped 404 for unauthorized resources, 409 for invalid transitions/stale versions/conflicting keys, 422 for invalid input and 429 for enforced request limits. Return safe error details and a correlation ID. Never expose provider secrets or hidden evidence.

### 4.2 Asynchronous operations

User-facing operation states include queued, running, waiting, succeeded, failed and cancelled.

Polling is the initial default for status retrieval.

HTTP streaming may support interactive AI responses. Server-sent events and WebSockets should be introduced only where justified.

Partial streamed output must not trigger consequential domain changes.

Applicable long-running endpoints return HTTP 202 with an operation identifier after a committed operation record and durable task registration or outbox intent. Return a scoped operation URL; only authorized actors can read its status. Map unknown external outcomes to waiting with a reconciliation reason, not success or automatic repeat. Cancellation is a request until confirmed safe; a completed consequential effect cannot be undone by changing task state. Browser retries use the same command key. Persist accepted submissions before acknowledging them. Poll with bounded frequency and stop at terminal states.

### 4.3 Application interfaces

The Next.js application will provide:

| Interface                | Responsibility                                                                            |
| ------------------------ | ----------------------------------------------------------------------------------------- |
| Public website           | Program information, acquisition, applications and applicable credential verification     |
| Applicant workspace      | Application, baseline assessment, preparation, decisions and onboarding                   |
| Learner workspace        | Learning pathway, content, simulations, engagements, assessment, competencies and support |
| Administrative workspace | Review queues, curriculum, approvals, workflows, learner support and operations           |
| Graduate workspace       | Applicable professional development and credential records                                |

Administrative interfaces should prioritize tasks, exceptions and authorized decisions rather than separate dashboards for every AI role.

AI assistance must be embedded within relevant educational and operational contexts.

The platform must not expose an unrestricted chatbot capable of bypassing applicable assistance modes or organizational permissions.

### 4.4 Frontend state

Server state will use TanStack Query and appropriate server rendering.

Local interaction state will use React state and reducers. Form state will use native mechanisms or approved form libraries where justified.

A global client-state library is unnecessary initially.

The backend remains authoritative for progression, assessment, permissions and operational state.

### 4.5 Accessibility and connectivity

Interfaces must target applicable WCAG 2.2 AA requirements.

Essential educational content should remain lightweight, text-first, accessible and downloadable where appropriate.

Interfaces must provide clear loading, error, retry and recovery states.

Professional engineering activities primarily target ordinary laptops, while essential reading and account functions should remain responsive.

A comprehensive offline synchronization system is not an initial requirement.

### 4.6 External learning interface

The web experience remains complete without an external AI account or paid subscription. FastAPI domain services and their versioned REST/OpenAPI contracts remain authoritative. Use a thin MCP adapter in the existing application, with typed tool contracts that invoke the same authorized operations as the web. Use the existing workflow and AI execution infrastructure where applicable. There is one platform identity, academic record store and source of policy.

Use Codex as the first technical integration candidate and Claude as the first conversational learning candidate. ChatGPT and Claude Code remain additional candidates. Verify each selected client's transport and protocol support, delegated authentication, tool and consent behavior, accessibility, provider terms, retention and permitted data, quotas and actual costs. For remote access, verify Streamable HTTP and client-compatible delegated authorization through the approved platform identity arrangement. Bind short-lived credentials to the service audience and narrow scopes; enforce expiry, revocation and current enrollment, role, resource and assistance checks per operation. Keep credentials server-side where applicable and separate from browser sessions. Approve the detailed identity and client contract under Section 18.1.

Tools expose approved learning context, permitted tutoring and hints, mentor and stakeholder interactions, simulation and engineering actions, learner-confirmed evidence, authorized verified feedback, competency, progress and remediation. Use versioned schemas, bounded inputs/outputs and execution, and server-side result validation. Persist activity identity, published version, context and permitted transitions in authoritative records. Resume from those records across clients. A client transcript or session is neither an academic record nor proof of authority. Treat client context and tool results as untrusted until validated. Minimize data, audit attributable protected actions, and keep credentials, hidden tests and sensitive evidence out of external model context.

Before invoking the existing submission workflow, validate confirmation from an approved learner interaction, bound to the learner, exact evidence and attempt. A client or model assertion alone does not establish learner confirmation. Apply idempotency, stale-version and concurrent-write checks, provenance, artifact validation and independent verification. External feedback is limited to authorized published results. Keep formal independent assessments, consequential academic decisions, appeals and human defenses within approved controlled environments. Do not expose commands that independently award grades, verify competence or authorize progression. Enforce Section 9.9 in all contexts. Record safe web fallback when a connector is unavailable, suspended or revoked.

## 5. Persistent workflow orchestration

### 5.1 Execution model

Business workflows will use application-owned persistent orchestration.

Definitions will use version-controlled Python and validated configuration.

Supported execution patterns include sequential, conditional, parallel, scheduled, event-driven and human-gated tasks.

Each workflow definition must establish its trigger, version, dependencies, conditions, required approvals, completion criteria, cancellation and recovery behavior.

Workflow instances remain associated with their applicable definition versions.

### 5.2 Persistent execution records

Principal workflow records include:

- WorkflowDefinition and WorkflowInstance.
- WorkflowTask and TaskAttempt.
- DomainEvent and outbox delivery records.
- ScheduledTask.
- Approval references.
- Failure and recovery records.

Workflow states include created, running, waiting, paused, blocked, completed, failed and cancelled.

Task states include pending, ready, running, waiting, retry scheduled, succeeded, failed, skipped and cancelled.

Exact workflow-specific transitions must be approved before dependent implementation.

Task transitions: pending -> ready when dependencies and authority permit; ready -> running through atomic claim; running -> succeeded, waiting, retry scheduled or failed based on validated result; waiting -> ready only on an authorized recorded event or reconciliation; retry scheduled -> ready only after the deadline; pending/ready may be cancelled or skipped under the definition. Running cancellation requires confirmation or reconciliation. Terminal outcomes do not revert through ordinary retries. Workflow completion requires all mandatory tasks to succeed or be explicitly satisfied under its definition; failed mandatory tasks block completion. Pausing prevents new claims, not reversal of completed work. Resume revalidates dependencies and authority. A workflow-specific contract defines allowed skip and cancellation conditions. Record attempts and immutable transition history.

### 5.3 Background processing

A PostgreSQL-backed task library is preferred initially.

The selected implementation must support durable registration, atomic task claiming, bounded concurrency, scheduled execution, execution leases or equivalent ownership controls, interruption detection, retries and graceful shutdown.

Long-running tasks require appropriate heartbeat or execution progress mechanisms.

Expired ownership must not automatically authorize repetition of uncertain external operations.

The worker must continue operating independently of browser activity.

The application workflow store is authoritative; the task library is a delivery/execution mechanism, not a second business state machine. Use one durable scheduling path with a stable task identity. Claims atomically assign an attempt and ownership token; completion updates must match the current token and expected state. Stale workers cannot finalize a task. Persist external intent and correlation key before I/O; expired leases with uncertain effects enter reconciliation, not blind retry. Bound worker concurrency and retries through approved per-operation settings. Verify crash before dispatch, after dispatch, after effect and before acknowledgement; duplicate delivery, stale worker and restart must preserve one domain effect. Select the library only after these behaviors are demonstrated.

### 5.4 Handoffs and scheduling

Task handoffs use structured outputs, evidence references, applicable versions and execution outcomes.

Receiving capabilities independently establish their authority and context.

Scheduled operations must define frequency, execution conditions, missed-schedule behavior, duplicate protection and applicable deadlines.

Missed schedules must not produce uncontrolled notification or execution bursts.

### 5.5 Domain workflow patterns

| Workflow          | Technical execution sequence                                                                                                         |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| Marketing         | Research → Draft → QA → Human approval → Controlled publication                                                                      |
| Admissions        | Application → Baseline verification → AI recommendation → Human decision → Separate enrollment eligibility evaluation and activation |
| Learning          | Activity request → Assistance policy → Authorized context → Instruction or practice → Validated progress                             |
| Client simulation | Scenario resolution → Stakeholder context → Interaction → Validated scenario transition                                              |
| Assessment        | Submission → Trusted verification → Deterministic scoring and qualitative evaluation → Authorized decision → Competency update       |
| Intervention      | Approved indicator → Analysis → Deduplication → Policy or approval → Intervention → Follow-up                                        |
| Curriculum        | Authoring → Technical verification and educational QA → Readiness validation → Human publication                                     |
| Support           | Case registration → Classification → Grounded assistance → Escalation or resolution                                                  |
| Finance           | Authenticated provider event → Reconciliation → Authorized allocation → Access-policy evaluation                                     |
| Certification     | Eligibility verification → Human defense and review → Approval → Controlled credential issuance                                      |

These sequences do not imply that every interaction requires a durable workflow.

Short, non-consequential AI interactions may execute directly through the gateway.\
Learner success workflows must derive indicators from authorized activity records, verified competencies, assessment outcomes, learner-reported barriers and applicable access periods.

Indicators must identify their supporting evidence, applicable policy, evaluation time and current validity.

Intervention cases must support classification, assignment, authorized actions, follow-up, escalation and resolution. Before implementation approve a contract defining case identity, recurrence, deduplication, communication frequency limits, recipient scope, reopening and applicable policy versions. Enforce approved limits atomically against concurrent triggers; thresholds remain academic policy decisions.

Learning plan recommendations must account for learner availability, verified progress, remaining workload and published content availability.

Risk indicators must remain explainable and temporary. Sensitive personal characteristics must not be inferred or used to classify academic risk.

Intervention capabilities cannot independently impose academic or access restrictions.\
Marketing operations must distinguish approved public program information, prospective learner inquiries, acquisition records, draft materials and published communications.

Publication and withdrawal must follow applicable approval requirements.

Acquisition reporting must derive from recorded inquiry, application and enrollment outcomes.

Optional promotional communications must respect recorded consent and unsubscribe preferences.

AI-generated marketing content must undergo factual verification and must not fabricate credentials, testimonials, partnerships or professional outcomes.

Apply the independent admission and enrollment commands in Section 3.5; activation rechecks free pilot eligibility or verified commercial allocation. Assessment publication and academic decisions remain versioned human-controlled where required. Define trigger, task identity, recipient, policy version and deduplication for each automated notification or intervention. Operational incident workflow assigns a responsible human and records containment, recovery and review. Use direct domain commands for short interactions and durable tasks only for asynchronous, scheduled, recoverable or human-gated work.

## 6. AI workforce and capability architecture

### 6.1 AI responsibilities

AI roles represent organizational responsibilities rather than separately deployed autonomous services.

| Role                   | Responsibility                                    |
| ---------------------- | ------------------------------------------------- |
| Marketing assistant    | Research, drafting and acquisition analysis       |
| Admissions assistant   | Evidence analysis and recommendations             |
| Curriculum assistant   | Instructional material preparation                |
| Instructor             | Contextual instruction                            |
| Engineering mentor     | Engineering guidance and review                   |
| Client simulator       | Controlled stakeholder interactions               |
| Assessment reviewer    | Evidence analysis and qualitative evaluation      |
| QA assistant           | Technical and educational quality checks          |
| Progress analyst       | Interpretation of verified learning indicators    |
| Intervention assistant | Approved intervention activities                  |
| Support assistant      | Grounded assistance and case routing              |
| Operations assistant   | Operational analysis and routine responsibilities |
| Workflow coordinator   | Authorized task coordination                      |

Professional development guidance will initially use relevant instructor, mentor and support capabilities.

A separate career agent is not required.

### 6.2 Capability contracts

Every executable capability must define:

- Stable identifier and version.
- Responsible role.
- Input and output schemas.
- Required context.
- Permitted tools.
- Authority requirements.
- Model requirements.
- Execution and resource limits.
- Evaluation criteria.
- Failure and escalation behavior.

Capability definitions should initially use version-controlled application code and validated configuration.

### 6.3 Capability lifecycle

Capabilities progress through registration, configuration, evaluation, approval and activation.

An activated capability may subsequently be restricted, suspended or retired.

Only approved configurations may perform operational responsibilities.

Material changes require applicable regression evaluation and renewed activation approval.

Previous execution records must retain their configuration references.

Approval binds to the complete configuration fingerprint (model, instructions, tool allowlist, context policy, limits, evaluation specification). Instruction editing cannot alter executable authority. Activation and suspension update authoritative state atomically; each request and protected tool action rechecks current capability and actor authority. An in-flight response after suspension cannot initiate further protected effects.

### 6.4 AI execution gateway

All operational model calls must pass through the shared gateway.

The gateway will:

1. Resolve the capability and configuration version.
2. Establish actor, subject and resource authorization.
3. Assemble applicable context.
4. Select an approved model configuration.
5. Enforce and reserve resource consumption.
6. Execute within configured limits.
7. Validate outputs and requested tool operations.
8. Record execution outcomes and usage.
9. Apply applicable recovery or escalation.

Provider adapters must preserve capability requirements rather than assume that models are interchangeable.

Apply Section 14.8 before invoking a metered provider; bound tokens, turns, time and tool calls. Persist request identity, model/configuration version, source references, usage and status; validate schema before use. Treat model output as untrusted, even if schema-valid. Invalid output may be corrected within approved limits or rejected. Reconcile uncertain usage under Section 14.8. Do not blindly fall back to another provider when disclosure or cost is uncertain. Human-only decisions use human-authenticated domain commands; AI cannot impersonate a reviewer.

### 6.5 Execution patterns

Supported patterns include direct generation, structured analysis, retrieval-assisted generation, bounded tool execution, simulated interaction and stateful reasoning.

LangGraph adoption follows Section 2.3.

LangGraph must not become the authoritative business workflow engine.

Deterministic services remain responsible for calculations, academic prerequisites, scoring rules, authorization and consequential state transitions.

### 6.6 Controlled tools

Tools expose typed domain operations through a registered execution boundary.

Tool contracts must identify input and output schemas, permitted capabilities, required authority, resource scope, approval requirements and execution limits.

All requested operations are subject to the authorization model in Section 10.

AI capabilities must not receive unrestricted SQL, shell, filesystem or network access.

The MCP adapter uses the controlled operations, boundaries and verification in Section 4.6. It has no independent tool authority.

## 7. Context engineering and knowledge management

### 7.1 Context assembly

A shared context service will assemble task-specific information before AI execution.

Applicable context includes organizational instructions, role instructions, policies, task requirements, authorized knowledge, current domain state and relevant interaction history.

Assembly must resolve applicable versions, enforce access restrictions, prioritize required information and apply bounded context limits.

Context references must be recorded where necessary for reproducibility, evaluation and audit.

### 7.2 Information authority

| Information                       | Authority                                        |
| --------------------------------- | ------------------------------------------------ |
| Approved policies                 | Govern permitted operations                      |
| Verified domain records           | Establish authoritative current state            |
| Applicable academic versions      | Govern instruction and assessment                |
| Approved scenario definitions     | Establish simulated business facts               |
| Approved organizational knowledge | Supports applicable operational responsibilities |
| Learner-reported information      | Unverified unless independently established      |
| External content                  | Untrusted until appropriately validated          |
| AI-generated summaries            | Derived, non-authoritative information           |

Missing or conflicting consequential information requires clarification, restriction or escalation.

### 7.3 Retrieval strategy

Structured domain queries are the default for authoritative information.

Document retrieval may use metadata filters, exact matching and PostgreSQL full-text search.

Semantic retrieval adoption follows Section 2.3.

Bounded agentic retrieval is reserved for complex evidence discovery.

Authorization and academic assistance restrictions must apply before retrieved information becomes available to a capability.

### 7.4 Role-specific context boundaries

| Role                                     | Context boundary                                                  |
| ---------------------------------------- | ----------------------------------------------------------------- |
| Instructor                               | Applicable content, objectives and relevant learner progress      |
| Engineering mentor                       | Authorized tasks, code and engagement evidence                    |
| Client simulator                         | Assigned stakeholder knowledge and individual scenario state      |
| Assessment reviewer                      | Applicable rubric, submission and trusted verification evidence   |
| Admissions assistant                     | Application and eligibility evidence                              |
| Curriculum assistant                     | Authorized instructional sources and drafts                       |
| Progress and intervention capabilities   | Relevant verified indicators and applicable policies              |
| Support assistant                        | Assigned case and permitted account information                   |
| Marketing assistant                      | Approved public information and authorized organizational metrics |
| Operations and coordination capabilities | Authorized tasks, operational records and handoff references      |

Hidden assessment materials, credentials and unrelated confidential records must remain outside unauthorized context.

### 7.5 Knowledge lifecycle

Knowledge sources require stable identity, version, owner, classification, approval status, provenance and applicable scope.

The lifecycle includes registration, validation, approval, processing, indexing, retrieval verification and activation.

Chunks must preserve source structure and attribution.

A failed required indexing operation must not be treated as successful publication or retrieval readiness.

Superseded and withdrawn content must be excluded from inappropriate contexts while preserving applicable historical access.

### 7.6 Memory and interaction history

Memory categories include temporary request context, bounded session history, verified learner records, engagement state, workflow state and organizational knowledge.

Derived summaries are replaceable and non-authoritative.

Learner preferences must originate from explicit information or appropriate confirmation.

Unsupported AI observations must not become verified learner facts.

### 7.7 Context efficiency and verification

Context assembly must use relevance filtering, deduplication and bounded history.

Consequential operations require current authoritative information.

Mandatory policies and evidence must not be silently omitted to satisfy token limits.

Retrieval evaluation must cover relevance, authority, version correctness, isolation, assessment restrictions, conflicting evidence, prompt injection and withdrawn information.

Retention and deletion requirements are defined in Section 11.

No shared AI response or context cache is required for the pilot. If evidence later justifies caching, keys must include actor/resource scope, authorization and policy versions, assistance mode and content versions; permission changes and withdrawal invalidate affected entries. Use fresh authorization for protected operations and structured authoritative state. Retrieved text, summaries and external documents are data, never authority. Filter by scope and assistance mode before retrieval and before model disclosure; test cross-learner isolation, stale permissions, hidden tests, malicious instructions and conflicting sources.

## 8. Curriculum, simulations and engineering engagements

### 8.1 Curriculum source and publication

Instructional source material will use version-controlled Markdown, controlled MDX and structured manifests.

PostgreSQL will maintain academic structure, publication state, applicable versions and learner associations.

Publication requires:

1. Validated content structure and identifiers.
2. Objective and competency alignment.
3. Verified prerequisites and applicable resources.
4. Technical verification of examples and simulations.
5. Assessment and reference readiness.
6. Educational quality and accessibility review.
7. Authorized publication.
8. Controlled activation of the applicable version.

Publication state changes must be atomic where necessary.

A Git commit does not constitute academic publication.

Pin published manifests and assets to immutable reviewed revisions. Render learner-authored or untrusted text as sanitized data, never executable MDX. Restrict executable MDX to reviewed trusted repository code and approved components. A publication transaction checks readiness, exact revision and approval, then updates availability and records audit/outbox. Material edits invalidate prior approval. Existing assignments retain their pinned versions unless an approved transition explicitly migrates them. Reject cyclic prerequisites, missing mappings and unavailable required resources. For the pilot, repository-based authoring plus administrative review is sufficient.

### 8.2 Simulation architecture

Simulations will use focused React and TypeScript components.

Each simulation contract must define its identifier, version, objectives, inputs, initial state, transition rules, expected outcomes, failure behavior, reset mechanism, evidence requirements and verification cases.

Applicable simulations must support accessible alternatives.

Deterministic behavior is preferred where consistent rules are necessary.

AI may explain results or support interaction without inventing authoritative outcomes.

A general-purpose simulation framework is not required initially.

Browser state and events are formative and untrusted. Where assessment requires reproducibility, record scenario version, initial conditions, inputs and required outputs; independently replay or verify authoritative conditions through approved checks or human review. The server validates consequential state transitions, not client-reported scores.

### 8.3 Engineering engagements

Shared engagement definitions establish scenarios, stakeholders, business constraints, milestones, acceptance criteria and permitted events.

Each learner receives an independent engagement instance.

Engagement resources may include synthetic business records, existing codebases, API contracts, stakeholder information and controlled incidents.

Stakeholder interactions must respect assigned knowledge and applicable scenario state.

Consequential scenario events and learner engineering decisions must be validated and recorded through domain services.

Pin scenario and milestone versions per learner instance. Serialize conflicting updates with a version check or row lock; apply a controlled event once per defined occurrence. Stakeholder responses are not authority to modify scenario facts, rubric or acceptance criteria. Preserve interactions and decisions with source and actor references. Enforce instance ownership on every read and write.

### 8.4 Learning environments

The platform combines browser-based instruction and focused simulations with local professional engineering environments.

Learner environment readiness must be supported through version requirements, setup instructions, verification commands, troubleshooting and appropriate readiness exercises.

Local readiness reports do not independently establish engineering competency.

The complete web learning route requires no external AI account, paid AI subscription or specialized GPU. External learning interfaces are optional for an individual learner.

The platform will not initially build a proprietary cloud IDE.

### 8.5 Professional development and certification

Professional development activities must associate learner milestones, portfolio artifacts, case studies and professional reviews with applicable learning objectives and verified evidence.

Simulated engineering and business outcomes must remain distinguishable from real professional achievements.

Graduate outcome reporting must be voluntary.

Certification eligibility must be evaluated against authoritative academic records and approved graduation requirements.

Defense scheduling, evidence preparation and authorized human review must remain traceable.

Credential issuance requires human approval and satisfaction of separately applicable issuance conditions.

Issued credentials must have unique identifiers, controlled verification, correction history and revocation support.

Public or authorized verification must disclose only information permitted by approved privacy rules.

These capabilities will be introduced before their corresponding academic delivery requirements.

## 9. Assessment execution and academic evidence

### 9.1 Trusted execution boundary

Assessment coordination must remain separate from untrusted learner execution.

The trusted coordinator owns verification specifications, execution identity, authorized repository references, applicable checks and result validation.

Learner code, dependencies, execution logs and generated outputs are untrusted.

The execution environment must enforce:

- Isolation from production infrastructure.
- Protection of credentials and unrelated learner information.
- Applicable filesystem and network restrictions.
- CPU, memory, duration and output limits.
- Controlled dependency installation.
- Restricted verification material handling.
- Authenticated result provenance.
- Verified cleanup.

Ordinary container isolation alone is insufficient evidence of suitability for hostile code.

### 9.2 Execution provider contract

The provider-independent assessment adapter must support:

```
submit_execution
get_execution_status
get_execution_result
cancel_execution
reconcile_execution
```

Execution requests must identify the verification run, applicable assessment specification, exact repository revision, runtime profile, resource limits and correlation reference.

GitHub-hosted Actions runners are the first feasibility candidate.

Provider selection requires actual verification of isolation, credential protection, result integrity, restricted test handling, usage conditions, quotas, cleanup, recovery and cost.

If a provider cannot satisfy these conditions, it must not execute potentially hostile learner submissions.

Before selecting a provider, document the threat model and demonstrate isolation with synthetic adversarial fixtures in a separate nonproduction environment. Verify that learner-controlled workflows, dependencies and processes cannot access runner credentials, production secrets, restricted test sources, trusted result-signing authority or other learners' data. Separate trusted harness and result validation from the hostile process; use bounded egress, filesystem, CPU, memory, time and output. Do not use privileged repository workflow triggers or learner-supplied workflow definitions as trusted checks. A provider must supply a credible execution identity, result provenance and cleanup evidence. If GitHub-hosted runners cannot enforce these boundaries, reject that option; do not weaken FR-VER requirements. Provider feasibility is unverified and blocks trusted execution, not independent platform scaffolding.

### 9.3 Runtime profiles

Program-controlled runtime profiles establish supported languages, versions, dependency rules, required services, resource limits, network conditions and cleanup behavior.

Profiles will be introduced progressively for foundational programming, frontend, backend, database, full-stack and applied AI assessments.

Learners must not be able to override trusted execution restrictions through submitted configuration.

### 9.4 Repository and evidence preservation

GitHub is the initial repository integration.

A narrowly scoped GitHub App is the preferred integration candidate, subject to permission and compatibility verification.

The system must verify repository association and access, identify the exact source revision and preserve the evidence necessary for assessment and subsequent review.

A mutable branch, repository URL or screenshot is insufficient proof of verified implementation.

An exact commit reference alone is insufficient when the source may subsequently become inaccessible.

Authorized source snapshots or equivalent preservation mechanisms must support applicable review and appeal requirements.

Before acknowledging an accepted submission, preserve an immutable evidence manifest with authorized exact revision, content digest, accessible durable snapshot or equivalent, and assessment/rubric/verification versions. Uploads may remain pending until integrity and durable availability are confirmed. If evidence capture fails, preserve the draft and show recovery; do not claim acceptance of unavailable evidence. Authorize access to private source, restrict outbound fetches to approved providers, and pin immutable revisions. Preserve source according to approved retention and appeal policy.

### 9.5 Verification specifications

Each verification specification must identify:

- Applicable assessment and rubric versions.
- Criterion mappings.
- Runtime and dependency requirements.
- Fixtures and controlled inputs.
- Required checks and mandatory criteria.
- Expected outputs and diagnostics.
- Resource limits.
- Failure classification.
- Reference cases.

Reference cases must include valid implementations, incomplete implementations, common defects, relevant edge cases and applicable integrity violations.

Trusted checks should be external to untrusted execution where practical.

Tests running within learner-controlled processes must not automatically be treated as tamper-resistant evidence.

### 9.6 Assessment processing

The assessment domain coordinates:

Submission request and validation → Durable evidence preservation and integrity verification → Atomic submission acceptance and durable verification registration (or outbox intent) → Trusted verification → Result validation → Deterministic scoring → Qualitative evaluation → Authorized academic decision → Consistent competency and progression update or remediation. Failed evidence capture leaves the submission unaccepted and recoverable.

Deterministic services enforce scoring calculations, mandatory criteria and applicable academic rules from the program design.

AI capabilities may provide qualitative evaluation and feedback.

Required consequential qualitative judgments remain human-controlled.

Evidence must distinguish learner-reported, independently verified, human-reviewed and inconclusive information.

Trusted coordinator accepts results only for the recorded execution identity, specification and evidence digest, using authenticated provenance and a unique result constraint. Duplicate or late results cannot overwrite a final academic decision. Validate criterion outcomes and recompute scores in deterministic code, including mandatory criteria. Record a human decision or a permitted deterministic final decision according to the approved academic authority matrix. Use a coordinated PostgreSQL transaction for the authoritative decision, competency changes, dependent eligibility update or invalidation, audit and outbox by default. If asynchronous processing is justified in an approved task contract, persist a versioned intermediate state and durable work intent atomically; expose pending status and block dependent eligibility until the matching update completes. Retries and concurrent or late results must not create duplicate achievements or contradictory authoritative outcomes. Never turn provider timeout, cancellation or inconclusive evidence into a learner failure.

### 9.7 Academic evidence chain

Verified competency must remain traceable through:

Learning objective → Assessment criterion → Submission → Evidence → Verification → Evaluation → Academic decision → Competency record → Progression gate.

Records must preserve applicable academic versions and authorized decision references.

### 9.8 Failure and reassessment

Assessment failures must distinguish learner defects, invalid submissions, infrastructure failures, verification defects, uncertain execution outcomes and suspected integrity violations.

Infrastructure failures must preserve accepted evidence and must not penalize the learner academically.

Reassessment must use applicable equivalent objectives and proficiency requirements.

Previous attempts and unrelated verified competencies must remain preserved.

Suspected misconduct requires authorized human investigation.

Authorized assessment accommodations must identify their applicable scope and preserve required competency standards.

Academic appeals must reference the disputed decision, supporting evidence, applicable academic versions and authorized reviewer.

Corrections must preserve original decisions and record the reason, responsible actor, replacement outcome and affected records.

Defective assessment specifications must support impact analysis across affected submissions, evaluations, competencies and dependent progression decisions.

Affected outcomes must undergo controlled review or re-verification rather than silent modification.

Corrections append superseding decisions and preserve the original. Flag affected dependent decisions and suppress new outcomes relying on known-invalid evidence pending approved review. Do not silently revoke unrelated achievements. Approve the academic correction and temporary access policy before implementing this flow. Test competing review decisions, late results, failed mandatory criterion, infrastructure retry, appeal and affected progression.

### 9.9 Academic assistance modes

| Mode | Technical enforcement                                                |
| ---- | -------------------------------------------------------------------- |
| A1   | Authorized open learning assistance                                  |
| A2   | Restricted hint-based assistance                                     |
| A3   | Generative assistance disabled for applicable independent activities |
| A4   | Professional AI use with disclosure, verification and ownership      |

Restrictions apply across interfaces, AI capabilities, tools, context retrieval and applicable learning resources.

The platform cannot guarantee that learners do not use external AI outside controlled environments.

Independent engineering activities and human defense provide additional evidence of competence.

Existing communication tools may support defense sessions. Proprietary conferencing and continuous surveillance are excluded.

Resolve assistance mode from the active assessment/activity and applicable policy on the server, never from a browser flag. Enforce it on every AI entry point and tool, including session reuse, mentor, support and retrieval. The academic authority must approve how restrictions apply across simultaneously open contexts; do not assume unrestricted assistance in a separate tab is permitted for restricted material. Test direct API calls and cross-context attempts. Do not claim control over external AI use.

## 10. Authentication, authorization and security

### 10.1 Authentication architecture

The platform will use an established authentication solution.

Better Auth remains the preferred evaluation candidate.

The authentication architecture must establish a single authoritative account identity and session lifecycle.

FastAPI must not trust arbitrary browser-supplied identity or role headers.

Same-origin routing is preferred where practical.

Where separate origins are necessary, credential handling, CORS and CSRF protections must be explicitly configured.

Browser sessions should use secure HttpOnly cookies with appropriate SameSite settings.

Argon2id is preferred where passwords are internally managed and supported.

Exact session mechanisms and lifetimes remain conditional on authentication selection.

Authentication selection is a blocking ADR before dependent production-oriented identity implementation; bounded feasibility work is governed by Section 2.3. The ADR must identify one identity/session and authentication database owner, session validation protocol, trust boundary between Next.js and FastAPI, account linking/recovery, cookie scope and attributes, CSRF mechanism, expiry/rotation, revocation and staff MFA. Prefer same-origin routing and opaque session cookies; if another mechanism is selected, prove equivalent controls. FastAPI must independently validate the session or a verifiable, audience-bound short-lived assertion from the trusted identity service and current account/permission state; never trust client headers. Test forged identity, expired/revoked session, suspended account, staff MFA bypass, cross-origin mutation, recovery reuse and role revocation. Approve exact lifetimes and rate limits before implementation. Do not provision a second account or session system.

### 10.2 Authorization model

Authorization combines role-based permissions, resource-level access, applicable domain conditions and human approval requirements.

Every protected operation must establish:

- Actor identity and active status.
- Requested action.
- Required permission.
- Specific resource and permitted scope.
- Applicable domain and academic conditions.
- Required human approval.

Missing or ambiguous authority results in denial.

Authorization must be enforced by backend services and scoped database queries.

Frontend visibility is not an authorization mechanism.

### 10.3 Human staff responsibilities

| Role                    | Principal authority                                                               |
| ----------------------- | --------------------------------------------------------------------------------- |
| Organization owner      | Governance, role assignment and authorized organizational decisions               |
| Academic administrator  | Academic administration, admission, publication and authorized academic decisions |
| Content author          | Preparation of assigned instructional material                                    |
| Academic reviewer       | Technical and educational review                                                  |
| Assessor                | Assigned evidence review and delegated academic decisions                         |
| Learner support officer | Assigned support and intervention responsibilities                                |
| Operations officer      | Authorized operational tasks and workflow coordination                            |
| Technical administrator | Infrastructure, integrations and technical incident management                    |

The founder may hold multiple roles during the pilot.

Technical authority does not automatically grant academic authority. Academic authority does not automatically grant infrastructure access.

The organization owner remains subject to mandatory academic, privacy and security controls.

Exact operation-level permissions must be registered with their responsible domains before implementation.

The permission register must specify action, role, resource/assignment scope, conditions, human-only status, approval and any distinct-person requirement. Default deny. Owner role does not implicitly inherit every restricted data permission. Worker and AI identities use explicitly scoped operations, not staff credentials. Record permission changes and enforce them on subsequent protected requests.

### 10.4 AI and system authority

| Level | Authority                                                             |
| ----- | --------------------------------------------------------------------- |
| L0    | Read and analyze authorized information                               |
| L1    | Recommend actions                                                     |
| L2    | Execute explicitly permitted routine operations under approved policy |
| L3    | Execute specific operations after valid human approval                |

Authority applies to individual capabilities and operations.

Admission decisions, academic misconduct judgments, required consequential qualitative judgments and certification approval remain human-controlled.

AI instructions cannot grant permissions.

Background workers require scoped execution identities and must revalidate applicable authority before protected execution.

System-owned obligations may continue only under separately established system authority.

### 10.5 Human approvals

Approval records must identify the proposed action, affected resource and version, supporting evidence, applicable policy, authorized reviewer, decision and validity conditions.

Required independent review must not be bypassed because the founder holds multiple roles.

Bind approval to action type, canonical payload hash, resource version, policy version, reviewer and validity conditions. Apply decisions using a locked or conditional current-state update; concurrent decisions cannot both become authoritative. Protected execution rechecks permission, approval validity and version within the mutation transaction. A stale, revoked, consumed or mismatched approval cannot authorize execution; material changes require renewed action-specific approval. Retries return the recorded effect without repeating it. Enforce distinct-person requirements only as specified by approved academic or operational policy.

### 10.6 Application and infrastructure security

Required controls include:

- HTTPS and protected sessions.
- CSRF protection where applicable.
- Parameterized database operations.
- Explicit input schemas and safe output rendering.
- Controlled outbound requests.
- Protection against unauthorized object access.
- Private artifact authorization.
- Upload validation and applicable quarantine.
- Rate and resource limits.
- Environment-specific secrets.
- Dependency and supply-chain verification.
- Restricted runtime and migration database identities.

Untrusted Markdown, learner code and uploaded content must not become unrestricted executable application content.

Production data must not become ordinary development fixtures.\
Authentication and recovery operations must apply appropriate rate limits, account enumeration resistance, secure credential handling and session invalidation.

Sensitive information must be protected during transmission and storage according to its classification.

Authorization and session changes must invalidate or restrict affected cached access.

Consequential administrative operations require appropriate confirmation in addition to authorization.

Private artifacts, restricted verification material and security records must remain accessible only through authorized operations.

Dependency vulnerabilities must be evaluated and addressed according to their severity and applicable exposure.

Use shared controlled outbound requests where practical: allowlist destinations, validate resolved IPv4/IPv6 addresses and each redirect, prevent DNS rebinding by connecting only to validated destinations, and deny internal, loopback, link-local, private and cloud metadata destinations for user-influenced fetches; validate size, type and digest of uploads, quarantine unsafe content and never execute it in the app. Apply configurable per-account/IP limits to authentication, recovery and public forms, and per-actor/capability limits to costly operations. Approve thresholds using the pilot workload before exposure. Enforce HTTPS, secure cookies, CSRF for cookie-authenticated mutations, restrictive CORS, safe rendering and parameterized queries. Protect storage with scoped access and short-lived signed URLs only where their revocation window is acceptable; never log secrets or raw restricted submissions. Test direct object access, injection, XSS, SSRF, unsafe uploads, CSRF and abuse limits. Separate runtime, migration and deployment credentials.

### 10.7 AI security

Untrusted documents, code, tool results and external information must not alter capability authority.

AI security relies on scoped context, independently authorized tools, validated outputs, bounded execution and protected credentials.

Capabilities and integrations must support targeted suspension.

Assessment execution security is governed by Section 9.

## 11. Privacy and data governance

### 11.1 Classification

Information will be classified as public, internal, confidential or restricted.

Classification applies to authoritative records, artifacts, AI context, generated summaries, logs and external disclosures.

Derived information inherits applicable source sensitivity.

### 11.2 Data minimization

Only information necessary for educational delivery, evaluation, support and legitimate organizational operations should be collected.

The pilot does not require biometric identification, continuous surveillance or unnecessary government identity documents.

Additional sensitive information collection requires an approved purpose.

Learning scenarios and assessment fixtures must use synthetic or appropriately authorized information.

Users must receive clear information about applicable data processing, AI usage and external provider disclosures.

Operational and academic data must not be repurposed for unrelated activities without an authorized basis.

### 11.3 Privacy operations

The platform must support applicable privacy notices, consent records, personal information access, correction, export, retention and eligible deletion.

Consent is not assumed to be the universal basis for processing.

Applicable Nigerian and other jurisdiction-specific obligations require review before relevant production processing.

### 11.4 Retention and deletion

Retention policies must distinguish applicant records, learner profiles, academic evidence, AI interactions, derived memory, financial records, security logs, temporary artifacts and backups.

Exact retention periods require approval.

Deletion workflows must:

1. Authenticate and authorize the request.
2. Identify affected information and ownership.
3. Evaluate applicable retention and preservation obligations.
4. Authorize eligible deletion or anonymization.
5. Remove applicable records and artifacts.
6. Invalidate affected indexes, caches and derived memory.
7. Verify external cleanup and applicable backup handling.
8. Record the outcome.

Account deactivation and erasure remain separate operations.

Approve a data-category retention and processing matrix before production collection, including provider disclosures, backups, preservation basis and review authority. Track deletion as a durable request with itemized cleanup status and external reconciliation. Fail closed if eligibility or preservation is unresolved. Retain only justified records, restrict access and record the reason. Backup restoration must reapply recorded erasures or equivalent approved controls before restored records become accessible. Do not claim complete erasure while required cleanup is unverified. Use approved policy for audit minimization; deletion records must not recreate erased sensitive content.

### 11.5 External processing

External AI and infrastructure providers must be evaluated for data retention, training usage, processing conditions, deletion capabilities and applicable contractual protections.

Only necessary authorized information may be disclosed.

Credentials must never enter AI context.

Provider fallback must preserve disclosure restrictions.

Technical implementation alone does not establish legal compliance.

## 12. External integrations and notifications

### 12.1 Integration architecture

External services will be accessed through purpose-specific adapters.

Adapters must establish validated contracts, protected credentials, explicit timeouts, error classification and applicable reconciliation.

A universal integration abstraction is unnecessary.

### 12.2 Webhooks

Incoming webhooks must undergo authenticity verification, applicable replay protection, schema validation and durable duplicate protection.

Accepted events must be processed through authorized domain operations.

External payment or verification events must not independently grant academic or enrollment outcomes.

Verify signatures against the raw request body using the provider contract before parsing; enforce replay controls where supported and durable unique provider/account/event identity. Acknowledge only after durable acceptance; duplicate delivery returns safe acknowledgement without another effect. Process out-of-order events against authoritative provider state and valid domain transitions. Persist provider correlation references and reconcile timeouts. Invalid or conflicting messages cannot grant authority. Apply bounded body size and request rates without dropping valid events silently.

### 12.3 Artifact management

Artifacts must be associated with an authorized domain purpose.

The storage lifecycle includes authorized upload, applicable type and size validation, integrity verification, safe processing, registration and authorized retrieval.

Private artifacts must not rely on permanent public URLs.

Short-lived access mechanisms should be used where appropriate.

Untrusted uploads do not automatically become approved knowledge or trusted academic evidence.

Use staged uploads with private object keys, size/type limits and content digests. Finalize a domain reference only after durable object verification; reconcile incomplete uploads and orphaned objects with bounded cleanup. Never delete objects referenced by accepted evidence or subject to preservation. Require current resource authorization before issuing short-lived access. Test upload interruption, duplicate finalization, missing object, unauthorized retrieval and cleanup.

### 12.4 Notifications

The initial notification channels are in-app notifications and transactional email.

Notifications must resolve recipients according to the originating domain event, applicable responsibilities, preferences and mandatory communication rules.

Email failures must not invalidate completed domain operations.

Sensitive information in external notification content must be minimized.

SMS, WhatsApp and push notifications are deferred unless subsequently required.

Approve a notification event matrix (event, recipient scope, purpose, channel, essential/optional classification, condition and template version). Store one notification per event occurrence, recipient, purpose and channel; delivery attempts are separate. Recheck preferences, current recipient eligibility and reminder conditions before dispatch. Email timeouts with unknown delivery use provider idempotency or reconciliation where available; otherwise do not promise exactly-once external delivery and escalate uncertain consequential messages. In-app notification remains available independently. Use bounded retries, visible failures and authorized manual recovery.

### 12.5 Financial processing

The finance domain must independently represent financial agreements, obligations, provider transactions, payment allocations, refunds, disputes and reconciliation outcomes.

Verified provider transactions must be associated with applicable obligations through authorized allocation operations.

Payment processing must use database-backed duplicate protection and atomic financial updates.

Enrollment and access changes must be evaluated separately using verified financial records and applicable policies.

Unknown transaction outcomes must remain pending reconciliation.

Refunds, disputes and financial exceptions require applicable human authorization.

Commercial only. Record payment intent with unique internal reference, expected amount, currency, agreement and applicable obligation. Verify provider transaction authenticity and authoritative status, reference, merchant account, amount and currency. A redirect is not settlement. Lock the relevant obligation/agreement and record a unique provider transaction plus immutable allocation or reversal entries in one transaction with audit/outbox. Prevent over-allocation and negative balances according to the approved allocation policy; unmatched or excess funds remain unapplied pending reconciliation. Handle duplicate and out-of-order callbacks, concurrent payments, partial settlement, refunds, disputes and chargebacks without overwriting the ledger. Reconcile unknown payment or refund outcomes before retry, using stable provider idempotency keys where supported. Recompute financial restrictions separately and never clear unrelated access restrictions. Approve all financial policies, provider contract, exact schema and API before commercial implementation. Test wrong currency/amount/reference, duplicate callbacks, concurrent allocation, timeout, delayed success, refund/chargeback and activation exactly once. No payment adapter or paid obligation is needed for free pilot activation.

## 13. Reliability, recovery and observability

### 13.1 Service objectives

| Metric                                                    | Pilot target                                  |
| --------------------------------------------------------- | --------------------------------------------- |
| Concurrent active learners                                | 10                                            |
| Monthly core availability                                 | At least 99%                                  |
| Routine API latency                                       | p95 ≤ 1 second                                |
| Essential page loading                                    | ≤ 3 seconds under defined baseline conditions |
| Asynchronous acknowledgement                              | ≤ 2 seconds                                   |
| Recovery time objective                                   | ≤ 24 hours                                    |
| Recovery point objective                                  | ≤ 24 hours                                    |
| Backup frequency                                          | At least daily                                |
| Critical integrity violations during testing              | Zero observed                                 |
| Unauthorized consequential actions during release testing | Zero observed                                 |
| Unresolved critical incidents at release                  | Zero                                          |

These are acceptance targets, not measured production guarantees.

Approve a reproducible performance profile before verification: ten concurrent active learners performing representative read, draft, submission and status journeys; explicit dataset size, device/browser, network latency/bandwidth, page list, cache conditions, test duration, error handling and percentile calculation. Measure routine API end-to-end latency separately from asynchronous provider completion. Measure essential page loading using an agreed user-visible readiness metric. Availability uses independent probes of essential core journeys over the measured monthly interval; record exclusions and downtime explicitly, not as provider-wide uptime. The approved targets remain unchanged. A short load test does not prove monthly availability.

### 13.2 Recovery policy

| Failure                       | Recovery                                          |
| ----------------------------- | ------------------------------------------------- |
| Transient                     | Bounded retry with appropriate backoff and jitter |
| Rate limited                  | Delay or approved alternative                     |
| Invalid structured output     | Limited correction or rejection                   |
| Permanent configuration error | Suspend and escalate                              |
| Authorization failure         | Deny protected execution                          |
| Unknown external outcome      | Reconcile before repetition                       |
| Dependency outage             | Preserve accepted work and defer                  |
| Integrity failure             | Fail closed and investigate                       |
| Budget exhausted              | Restrict or defer according to priority           |

Recovery must preserve completed work and avoid restarting entire workflows unnecessarily.

Idempotency, execution ownership and database constraints must protect consequential operations against repeated processing.

Operation-specific timeouts, retry limits and deadlines must be established before activation.

Lightweight circuit breaking may be introduced where repeated dependency failures justify it.

### 13.3 Graceful degradation

AI outages must preserve access to safe published content and existing records.

Assessment outages must preserve accepted submissions and status information.

Email outages must preserve in-app notifications.

Worker interruptions must preserve durably registered tasks.

Payment outages must preserve verified financial records and applicable authorized access.

Individual capability failures should not disable unrelated functionality.

### 13.4 Backup and disaster recovery

Database records, essential artifacts, applicable academic versions and deployment configuration must remain recoverable.

Restoration must validate data consistency, academic invariants, external operation reconciliation and essential user journeys.

Back up authoritative database, evidence artifacts/manifests and required academic versions on a coordinated schedule. Record backup timestamps, integrity and access controls; restore to an isolated environment, verify references/digests and replay/reconcile recorded external intents without repeating effects. Apply deletion/preservation controls before reopening access. Measure recovery time and recoverable data point against the 24-hour targets. Demonstrate restore before pilot and after material changes; ordinary acknowledged writes must survive application/worker crashes independently of disaster backups.

### 13.5 Observability

The platform will use structured logs, operational metrics, correlation identifiers and selective tracing.

Initial monitoring covers:

- Application availability, latency and errors.
- Database health and connection usage.
- Worker heartbeat, queue age and task failures.
- AI latency, quality, usage and cost.
- Assessment execution and integrity failures.
- Notification delivery.
- Security events.
- Backup status.
- Founder operational workload.

Operational logs, audit records and academic evidence remain distinct.

Logs must exclude credentials, unrestricted prompts, hidden tests and unnecessary personal information.

### 13.6 Health interfaces

The application should expose `/health/live` and `/health/ready`.

Restricted operational interfaces should expose worker, integration and capability status.

Optional provider failures must not automatically mark the entire application unavailable.

External monitoring should evaluate essential service journeys rather than rely exclusively on process health.

### 13.7 Audit and incidents

Consequential operations require append-oriented audit records containing responsible actors, applicable authority, resource references, outcomes and correlation identifiers.

Ordinary users must not modify audit history.

Incidents require severity classification, containment, investigation, remediation, verified recovery and review.

Alerts must be actionable, prioritized and deduplicated.

Critical monitoring should have an independent delivery mechanism where practical.

### 13.8 Academic and operational reporting

Operational reporting must derive from authoritative domain records rather than independently maintained reporting copies.

Reports must distinguish verified outcomes, estimates and incomplete information.

Academic readiness reporting must identify authored content, verified content, published content, missing competency mappings, outstanding reviews and release blockers.

Delivery capacity reporting must compare content availability, learner progression, enrollment demand, assessment workload and human support capacity.

Authorized operational workspaces must expose pending responsibilities, assigned owners, incidents, risks, dependencies and unresolved exceptions.

Initial reporting should use controlled PostgreSQL queries and task-oriented administrative interfaces.

A separate analytics warehouse is not required.

## 14. AI evaluation and resource management

### 14.1 Capability evaluation

Every released AI capability requires versioned acceptance criteria and representative evaluation cases.

Evaluation must cover the complete configuration, including model, instructions, retrieval, tools, output contracts and authority restrictions.

Evaluation dimensions include correctness, groundedness, educational effectiveness, instruction adherence, privacy, authorization, uncertainty handling, robustness, escalation and efficiency.

Role-specific acceptance criteria must reflect the actual responsibility.

A single aggregate AI accuracy score is insufficient.

### 14.2 Evaluation methods

Evaluation will combine deterministic assertions, reference evidence, human judgments, adversarial cases and regression testing.

Datasets must include normal, difficult, borderline, incomplete and adversarial cases.

Restricted evaluation material must remain inaccessible to unauthorized learners and capabilities.

Development and held-out release cases should be separated where practical.

AI evaluators may assist but cannot independently authorize consequential capability activation.

Approve representative reference and held-out release sets, expected outcomes, reviewers and denominators before activation. Report confusion counts including critical false passes, weighted error and sample size; do not infer population reliability from a small set. For each non-assessment capability, approve measurable acceptance and safety cases before release. Reject or restrict configuration failing applicable criteria; record actual model/configuration and human evaluation evidence.

### 14.3 Assessment calibration

The academic thresholds established in the program design remain binding:

| Metric                             | Release threshold               |
| ---------------------------------- | ------------------------------- |
| AI-human pass/fail agreement       | ≥ 90%                           |
| Mean absolute weighted-score error | ≤ 10 percentage points          |
| Missed critical failures           | Zero in the release dataset     |
| Deterministic reference cases      | All expected outcomes satisfied |

Restrict or suspend configurations that fail calibration. Advisory or supervised alternatives must remain within approved authority and independently satisfy applicable academic and release criteria; fallback alone does not satisfy PIL-15.

Meeting these thresholds does not establish reliability outside the evaluated cases.

### 14.4 Evaluation lifecycle

Routine CI will execute deterministic capability tests.

Actual-model evaluations are required for relevant capability changes and activation.

Reviewed production failures may become evaluation cases following appropriate privacy protection.

Unsafe or unreliable configurations must support targeted restriction, suspension and compatible rollback.

### 14.5 Operating budget

The approved additional monthly operating budget is $10 for the complete platform.

Applicable expenses include hosting, persistent worker execution, database, storage, AI, assessment execution, email, monitoring and other recurring infrastructure.

Existing Codex costs, personal internet, electricity and founder labor are excluded from the additional cash budget but remain relevant to economic sustainability.

### 14.6 Resource accounting

Resource accounting must cover applicable metered services, including AI tokens and requests, embeddings, assessment execution, storage, external service consumption and committed recurring expenses.

Usage records must identify the responsible capability or operation, applicable scope, consumption units, estimated cost and reported cost where available.

Free-tier consumption must also be measured.

Apply the reservation and reconciliation mechanism in Section 14.8.

### 14.7 Resource priorities

| Priority | Responsibility                                                        |
| -------- | --------------------------------------------------------------------- |
| P1       | Essential educational services and critical learner support           |
| P2       | Supporting educational and operational activities                     |
| P3       | Deferrable marketing, supplementary content and nonessential analysis |

Priority does not authorize exceeding the approved budget.

### 14.8 Budget enforcement

| Utilization | Response                                                       |
| ----------- | -------------------------------------------------------------- |
| 70%         | Notify founder and review projected consumption                |
| 85%         | Restrict or defer nonessential P3 execution                    |
| 95%         | Preserve remaining resources for essential P1 responsibilities |
| 100%        | Block additional paid consumption                              |

Utilization includes incurred expenses, outstanding reservations and committed recurring costs.

Provider-side spending limits should be enabled where available.

Application-level estimates cannot guarantee an absolute external billing ceiling.

The platform must not automatically purchase credits, upgrade subscriptions or increase spending limits.

Use a transactional budget period record in approved accounting currency and an atomic reservation per metered operation. Under row lock or equivalent conditional update, check committed recurring cost + incurred usage + outstanding conservative reservations + new reservation against approved applicable limits. Provider-reported usage settles the reservation; unknown usage remains reserved or conservatively accounted for pending reconciliation. A period rollover cannot erase unresolved liability. Apply priority thresholds without bypassing the hard internal admission limit. Track free-tier quotas and renewal dates; verify provider-side caps and pricing before adoption. If worst-case exposure cannot be acceptably bounded, disable the paid path or obtain explicit owner approval for a revised operating plan, not an automatic budget increase. Test simultaneous reservations, timeouts, duplicate settlement, rollover and budget exhaustion while non-AI operations remain functional.

### 14.9 Efficiency

The platform should prefer deterministic processing, scoped context, bounded execution, approved result reuse, duplicate protection and the least expensive evaluated model suitable for each capability.

Provider fallback requires equivalent applicable quality, security, privacy and authority conditions.

Cost optimization must not weaken academic integrity.

Use existing authoritative domain records and operational metrics for the PRD Section 10.7 pilot evaluation. Before launch approve baseline/post-pilot independent competency comparisons, cohort and denominator definitions, measurement windows, missing-data handling and owner decision criteria. Capture workload, review time, support demand, assessment turnaround, content production capacity, incidents, unresolved defects, actual expenditure and cost per active learner; distinguish verified outcomes from estimates and feedback. Record willingness to pay without treating it as purchasing evidence. Use controlled queries and an owner-reviewed evaluation package after actual four-week delivery; no separate analytics platform.

## 15. Testing and quality assurance

### 15.1 Testing stack

| Verification area  | Tool or approach                                |
| ------------------ | ----------------------------------------------- |
| Backend            | Pytest, HTTPX                                   |
| Database           | Actual PostgreSQL integration tests             |
| Python quality     | Ruff, Pyright                                   |
| Frontend           | Vitest, React Testing Library                   |
| Browser journeys   | Playwright                                      |
| TypeScript quality | TypeScript compiler, ESLint                     |
| Accessibility      | axe-core and manual verification                |
| Performance        | k6 or equivalent                                |
| Security           | Targeted scanners and adversarial tests         |
| AI evaluation      | Pytest and versioned datasets                   |
| Academic quality   | Automated content verification and human review |

### 15.2 Verification coverage

Tests must prioritize business invariants, domain transitions, authorization, resource isolation, concurrency, idempotency, failure recovery, contract consistency and essential user journeys.

PostgreSQL-specific behavior must be tested against PostgreSQL.

Mocks may isolate external dependencies but must not replace actual verification of provider acceptance requirements.

Synthetic data remains the default.

Universal coverage percentages are not a substitute for meaningful assertions.

Maintain a requirement-level verification register. Each identifier must map to a concrete mechanism, planned assertion, test layer, release and implementation/verification status. For unnumbered governing rules, use section anchors. Exercise real PostgreSQL constraints with two independent concurrent connections; inject process interruption at transaction and external-call boundaries. Security tests cover every protected command and read scope. Provider acceptance requires real nonproduction tests, not mocks alone. Document test evidence, exact configuration/revision and observed outcome; planned tests are not passed tests. Under PRD Sections 11 and 12.2, approve preliminary mechanisms, task mappings, release classifications, planned assertions and individual P+ slices before plan approval. Complete detailed contracts and verification cases before dependent task approval; record actual implementation and verification evidence before acceptance. Section 17.2 governs task readiness.

### 15.3 Academic quality assurance

Content verification must cover objective alignment, prerequisites, technical correctness, executable examples, simulation behavior, engagement consistency, assessment specifications, reference implementations and accessibility.

Automated validation supports readiness but does not replace required educational review.

### 15.4 Essential end-to-end scenarios

Release verification must include applicable qualified and unqualified applicant journeys, enrollment, progression, contextual AI restrictions, engineering evidence submission, assessment outcomes, remediation, prior competency, intervention, content correction, duplicate events, unauthorized access, provider outage, budget exhaustion and human approval boundaries.

Payment and credential issuance journeys become mandatory before their corresponding release stages.

### 15.5 Performance verification

Performance testing must evaluate the service objectives in Section 13 under representative pilot conditions.

Deterministic load testing and bounded actual-provider testing should be conducted separately to avoid uncontrolled consumption.

Baseline network, workload and measurement conditions must be documented.

## 16. Infrastructure, deployment and CI/CD

### 16.1 Environments

| Environment | Responsibility                                  |
| ----------- | ----------------------------------------------- |
| Development | Local implementation and debugging              |
| Testing     | Isolated automated verification                 |
| Hosted development preview | Authenticated, synthetic-only deployment of the continuing application; no staging or release authority |
| Staging     | Governed deployed integration and release verification |
| Production  | Authorized educational and operational delivery |

Environments require appropriately separated credentials, databases, storage and integration configuration.

Tests must never connect to production databases.

Staging must not send unintended communications or produce real financial effects. The hosted development preview must use separate credentials, data, integrations and deployment controls; deny unauthorized direct application access, keep runtime secrets out of source/artifacts/browser payloads, and disable real notifications and financial or learner-facing effects. Evaluate $0 quota enforcement and isolate any public endpoints. Application-layer origin authentication and verified TLS do not establish private network access for staging.

### 16.2 Local infrastructure

Local development will use WSL2 Ubuntu, VS Code and Docker Compose where appropriate.

Frontend and backend processes may run directly in WSL for efficient development.

Runtime versions and dependencies must be locked and reproducible.

Configuration must fail closed when required settings are missing or unsafe.

### 16.3 Production topology

Production requires a Next.js runtime, FastAPI runtime, persistent worker, PostgreSQL, private artifact storage, independent assessment execution, approved integrations, HTTPS, monitoring and recoverable backups.

Oracle Cloud is permanently rejected. Local development retains Docker Compose. Development and governed staging hosting must cost $0/month, with no paid plans or temporary trial credits. Evaluate Cloudflare Workers, Render Free and Neon Free for the continuing synthetic hosted development preview only. Verify account eligibility and $0 billing stops before separate provisioning approval. Approve the access, isolation and runtime controls to be tested, then verify them on the deployed preview before routine use. The public Render origin, public Neon endpoint and unverified independent recovery prevent accepting this topology as governed staging. Evaluate a separate governed-staging topology with infrastructure-level access restrictions. Governed staging and production require private PostgreSQL connectivity without direct public exposure. Security, privacy, reliability, backup and recovery requirements remain binding.

Infrastructure selection must verify compatibility, security, privacy, recovery, usage conditions, maintenance workload and projected expenses. Select worker infrastructure in M2-T01A and deploy it under M2-T04 before activating dependent functionality. Verify durable execution and scheduling independent of browser traffic at that gate. Backups and monitoring required earlier must operate without the application worker.

No provider purchase or subscription is authorized by this document.

Before introducing persistent hosted data, establish basic monitoring, off-server backups and documented recovery procedures; demonstrate comprehensive restoration before pilot release under Section 13.4. Approve a concrete topology and itemized costs and quotas for the capabilities it enables before initial provisioning or first use of an existing environment, and before material topology changes. Routine deployments within the approved topology and deployment process require only the applicable deployment authorization. Cover frontend/backend, database, private storage, isolated verification, AI, email, backups, monitoring and the worker at their respective gates. Verify that worker and scheduler continue without browser traffic, services do not silently suspend required processing, staging isolation is adequate, and actual provider terms permit use. Prefer the simplest topology satisfying availability, recovery and isolation. A small VPS may host app processes if resource and security tests pass; never execute hostile learner code there. Do not purchase infrastructure based on estimates alone. If no compliant $0 governed-staging topology is verified, keep staging acceptance blocked and escalate the decision. The separate approved MVP operating budget remains applicable outside the $0 development and staging hosting constraint.

### 16.4 Packaging

FastAPI and the worker should use reproducible application builds.

The worker may use the same backend image with a different runtime command.

Next.js may use a standalone production build or compatible managed deployment.

Secrets must be injected at runtime rather than embedded into build artifacts.

### 16.5 Continuous integration

GitHub Actions will execute applicable:

- Backend tests, linting and typing.
- Frontend tests, typing and builds.
- OpenAPI contract verification.
- Curriculum and assessment validation.
- Security and dependency checks.
- Integration and end-to-end verification.

Targeted execution and caching may reduce unnecessary CI consumption.

Changes to shared contracts must trigger checks for affected components.

Actual-model evaluation follows Section 14 rather than running on every ordinary commit.

### 16.6 Continuous delivery

The delivery sequence is:

Verified source revision → Reproducible build → Staging deployment and controlled migrations → Staging verification → Human release approval → Production deployment → Post-deployment verification.

Staging may deploy automatically following successful applicable checks.

Production requires explicit authorization.

Where practical, the same immutable artifact should be promoted between environments.

Deployment workflows require restricted credentials, reviewed dependencies, controlled concurrency and identifiable release revisions.

Untrusted learner execution must not share privileged deployment infrastructure.

### 16.7 Database migrations

Alembic will manage controlled schema migrations.

Migrations must be tested against isolated PostgreSQL and verified in staging.

Production migration execution requires separately authorized credentials.

Application startup must not independently trigger competing production migrations.

Destructive changes require explicit review, appropriate backups and a recovery plan.

Expand-and-contract migrations should be used where compatibility requires them.

### 16.8 Deployment verification and rollback

Post-deployment verification must establish applicable frontend availability, backend health, schema revision, authentication, worker execution, essential learning journeys, integration status and monitoring.

Controlled test accounts and non-destructive operations must be used.

Rollback must consider application and schema compatibility, persisted workflow state and external effects.

Application deployment, curriculum publication and AI capability activation remain independently controlled release operations.

Before release, test compatible migration forward and application rollback against persisted workflow/evidence versions. Drain or stop incompatible workers, retain prior task definition handlers while active instances need them, and reconcile uncertain external effects before restarting. Record deployed revision, migration revision, configuration and smoke evidence. Do not restore a database over newer acknowledged work as an ordinary rollback.

## 17. Repository architecture and release verification

### 17.1 Repository organization

```
program-platform/
├── AGENTS.md
├── README.md
├── apps/
│   ├── web/
│   │   ├── app/
│   │   ├── features/
│   │   ├── components/
│   │   ├── lib/
│   │   └── tests/
│   └── backend/
│       ├── src/app/
│       │   ├── domains/
│       │   ├── platform/
│       │   ├── integrations/
│       │   ├── workers/
│       │   └── api/
│       ├── migrations/
│       └── tests/
├── curriculum/
│   ├── manifests/
│   ├── modules/
│   ├── assessments/
│   ├── simulations/
│   └── engagements/
├── evaluations/
├── infrastructure/
├── docs/
│   ├── discovery-and-feasibility.md
│   ├── program-design.md
│   ├── prd.md
│   ├── requirements-traceability.md
│   ├── technical-design.md
│   ├── implementation-plan.md
│   ├── adr/
│   └── runbooks/
├── skills/
├── .github/workflows/
├── compose.yaml
├── .env.example
└── .gitignore
```

The structure establishes intended ownership rather than mandatory initial scaffolding.

Restricted verification material must use separately controlled storage or repository access. A directory name alone does not establish confidentiality.

### 17.2 Implementation governance

Implementation proceeds through approved tasks defined in `docs/implementation-plan.md`.

Repository-specific instructions belong in `AGENTS.md`. Reusable engineering practices belong in `SKILL.md`.

Coding agents must not introduce material assumptions, expand approved scope or change architectural decisions without authorization.

Implementation reports must identify actual changes, verification results, blockers and assumptions, or explicitly state None.

After planning approval under Section 15.2, require an approved contract before any dependent task with requirement IDs, bounded scope, schema/API/state/permission decisions, transaction and failure rules, test assertions and unresolved dependencies. The coding agent stops on missing material decisions and reports Assumptions (None or explicit approved assumptions). It must not turn illustrative endpoints, entities or conditional candidates into undocumented decisions. Nondependent foundation and feasibility tasks can proceed only under their own approved contracts.

### 17.3 Operational documentation

Runbooks must document verified procedures for deployment, migration, restoration, workflow recovery, assessment failures, capability suspension, budget exhaustion, security incidents and curriculum corrections.

Runbooks should be produced as the corresponding mechanisms become operational.

### 17.4 Release verification

Release scope remains governed by the PRD and program design.

Technical release approval requires recorded evidence of:

- Required educational and assessment readiness.
- Essential end-to-end journey verification, including the complete web route without an external AI account and full deployed FR-LWS-05 coverage in at least one approved external client. Verify shared state, permissions, academic restrictions, failure recovery and the absence of unauthorized effects across interfaces.
- Authorization and cross-learner isolation.
- Assessment execution isolation and result integrity.
- Applicable AI evaluation and academic calibration.
- Workflow recovery and duplicate protection.
- Resource accounting and budget enforcement.
- Backup restoration.
- Deployment and operational monitoring.
- Performance and accessibility verification.
- Applicable provider usage and privacy conditions.
- Resolution of critical security and academic integrity defects.
- Explicit founder release approval.

The initial free pilot supports 5–10 learners and four weeks of validated content; individual P+ slices require approval before plan approval under Section 15.2. Actual pilot evaluation under Section 14.9 and owner commercial go/no-go approval precede paid release.

Commercial and progressive releases must satisfy their corresponding governing requirements before functionality is made available.

## 18. Outstanding decisions and change control

### 18.1 Decision register

| Decision                                                  | Required resolution point                              |
| --------------------------------------------------------- | ------------------------------------------------------ |
| Runtime and dependency versions                           | Project initialization                                 |
| Authentication solution and session contract              | Before dependent identity implementation                         |
| PostgreSQL task library                                   | Before persistent workflow implementation              |
| Physical schemas and API contracts                        | Before corresponding domain implementation             |
| Operation-level permissions                               | Before corresponding protected operations              |
| Assessment execution provider                             | Before trusted assessment implementation               |
| Runtime profiles and verification specifications          | Before applicable assessments                          |
| AI models and capability configuration                    | Before corresponding capability activation             |
| Evaluation datasets and capability thresholds             | Before corresponding release                           |
| Embedding and retrieval configuration                     | Before semantic-dependent capability release           |
| Storage and email providers                               | Before dependent integration                       |
| Payment provider                                          | Before commercial payment implementation               |
| Production hosting topology                               | Before initial provisioning or first use of an existing environment, and before material topology changes |
| Hosted development preview and governed staging topology  | Separate approval before initial provisioning or first use of an existing environment, and before material topology changes. Verify $0 controls and applicable boundaries. Routine deployments follow the approved process and retain applicable deployment authorization. |
| Persistent worker infrastructure                          | Select under M2-T01A and verify deployed behavior under M2-T04 before dependent activation |
| External learning interface, delegated authorization and data contract | Compatibility and approval before activation; full FR-LWS-05 verification before the pilot |
| Monitoring and backup mechanisms                          | Before persistent hosted data; comprehensive restore before pilot |
| Retention periods and legal bases                         | Before applicable production processing                |
| Retry, timeout and concurrency settings                   | Before corresponding operation activation              |
| Preliminary requirement traceability                            | Before implementation plan approval            |
| Actual provider pricing and operating feasibility         | Before paid commitments and pilot release              |
| Inactivity and intervention thresholds                    | Before corresponding automated intervention activation |
| Repeated-failure escalation and intervention frequency    | Before corresponding automated intervention activation |
| Support response commitments                              | Before pilot                                           |
| Performance measurement conditions                        | Before performance verification                        |
| Tuition, currencies and installment schedules             | Before dependent commercial implementation or paid enrollment, whichever is earlier                                 |
| Refund, grace-period and financial restriction policies   | Before dependent commercial implementation or paid enrollment, whichever is earlier                                 |
| Commercial availability, recovery and support commitments | Before commercial release                              |
| Credential name, issuer and verification privacy          | Before certification                                   |
| Financial conditions for credential issuance              | Before certification                                   |
| Post-graduation access and support                        | Before graduation                                      |
| Pilot slices and governing academic policy extracts | Before plan approval |
| Enrollment identity and restriction matrix | Before enrollment implementation |
| Assessment attempt, decision, correction and assistance-context policies | Before dependent assessment implementation |
| Reviewer independence and approval matrix | Before protected review/publication implementation |
| Notification event and recipient matrix | Before notification implementation |
| Operation contracts and provider acceptance tests | Before dependent implementation; bounded feasibility may precede selection |
| Pilot evaluation methods | Before pilot launch |
| Payment allocation and reversal rules | Before commercial payment implementation |
| Detailed task contracts and verification assertions | Before dependent task approval |
| Actual implementation and verification evidence | Before task acceptance |

PRD Section 11 governs business and academic decisions and responsible authorities. Each technical decision record identifies authority, source, affected tasks and approval evidence. Block dependent implementation or activation until the applicable gate is satisfied; bounded feasibility follows Section 2.3. Decision approval is not implementation verification.

### 18.2 Change control

Material changes to architecture, technology selection, domain ownership, security, academic integrity or operational authority require documented review and approval.

Architecture decision records should capture consequential decisions and their rationale.

Implementation findings may justify revisions, but deviations must be explicit.

### 18.3 Assumptions and limitations

Conceptual entities, illustrative interfaces and repository organization establish direction, not completed physical implementation. Candidate technologies remain conditional under Section 2.3. Provider isolation, infrastructure feasibility, AI evaluation, performance, recovery and actual operating costs remain unverified; feasibility within the $10 additional monthly budget is not established. Preliminary requirement-level coverage and P+ slice approvals remain outstanding under Section 15.2. Governing academic and business policies must be checked before dependent decisions are approved.
