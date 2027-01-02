# Implementation Plan

**Version:** 1.1\
**Status:** Approved

## 1. Purpose

Deliver an AI-augmented software engineering educational program supported by an AI-native learning and operations platform.

Implementation combines software engineering, curriculum production, academic assessment and AI workforce development through incremental, independently verified milestones.

## 2. Governing Documents

| Document | Version | Responsibility |
| --- | --- | --- |
| Discovery and Feasibility | 1.1 | Business direction, constraints and feasibility |
| Program Design | 1.1 | Academic structure and educational standards |
| Product Requirements Document | 1.3 (approved) | Functional and nonfunctional requirements |
| Technical Design | 1.3 (approved) | Architecture and technical decisions |
| Requirements Traceability Register | 0.4 (owner approved) | Requirement mappings, pilot slices and verification tracking |

This implementation plan defines delivery scope, sequencing, dependencies and acceptance conditions.

PRD and Technical Design v1.3 are the approved baseline. The governing academic inputs and reconciled register are recorded in Section 12. Material conflicts block dependent work.

## 3. Implementation Strategy

Deliver incrementally using AGENTS.md and the reusable development SKILL.md. Engineering, curriculum, assessment and AI capability work proceed together under Section 10.1. Apply task and milestone acceptance in Section 16. Establish staging and CI/CD in M0; local work may proceed while hosting is blocked, but M0 cannot close without staging evidence. Release authorization is governed by Section 20.

## 4. Technology and Infrastructure

Use the approved stack in TD Sections 2.2–2.3. Lock verified dependency versions. Authentication and task library selection remain gated. The MCP adapter and one verified external interface are required for the MVP. Client approval and activation are gated under Sections 5 and 11. LangGraph and pgvector remain optional and require demonstrated need and approval.

### 4.1 Hosting Strategy

Oracle Cloud is permanently rejected. Retain the approved local Docker Compose stack. Evaluate Cloudflare Workers, Render Free and Neon Free for a continuing hosted development preview of the actual application on synthetic data only. Consider GitHub Actions within enforced free allowances. Keep the preview separate from governed staging and production.

| Component | Candidate or decision gate |
| --- | --- |
| Local development | Existing Ubuntu and Docker Compose configuration |
| Hosted development preview | Cloudflare Workers, Render Free and Neon Free under the hosting ADR |
| Governed staging | Select a separate $0 topology after verifying infrastructure-level access restriction, private database access and recovery |
| Persistent worker | Select under M2-T01A and deploy under M2-T04 before dependent activation |
| Artifact storage | Cloudflare R2 remains a candidate, subject to applicable controls and cost gates |
| Transactional email | Resend |
| Assessment execution | GitHub-hosted runners, conditional on isolation verification |
| AI inference | Approved OpenAI, Gemini and Groq configurations |
| Monitoring | Suitable free-tier monitoring |

Verify account eligibility, provider terms, runtime compatibility, capacity, isolation, backup/recovery and binding billing controls. Record the approved topology before provisioning. Provider evaluation, preview acceptance and governed-staging acceptance are separate. The preview cannot authorize learner use or count as staging evidence.

Untrusted learner code must execute outside the trusted application infrastructure.

### 4.2 Operating Budget

Development and staging hosting, including the hosted development preview, must cost $0/month without paid plans or temporary trial credits. The separate additional MVP operating budget does not authorize development or staging hosting expenditure.

Total additional monthly operating expenditure must not exceed $10 without explicit approval.

Cost projections must include applicable compute, database, worker, AI inference, assessment execution, storage, backups, network traffic, email, monitoring and other recurring expenses.

Provider pricing, quotas, privacy conditions, commercial terms and technical suitability must be verified before adoption.

Verify sustainable quotas and total costs; apply TD Sections 14.5–14.8 for reservations, reconciliation and spending controls. No automatic paid consumption.

## 5. Implementation Milestones

### M0. Application Foundation and Initial Deployment

**Objective:** Establish a reproducible development environment and working staging deployment.

| Task | Implementation scope | Acceptance criteria |
| --- | --- | --- |
| M0-T01 | Initialize monorepo and development tooling | Repository structure established; applicable dependencies locked; development setup documented. |
| M0-T02 | Scaffold Next.js frontend | Application starts, builds and passes initial automated tests. |
| M0-T03 | Scaffold FastAPI backend | API starts; configuration validation, health endpoints and initial tests work. |
| M0-T04 | Configure PostgreSQL and Alembic | Database connectivity, isolated test database and migration execution verified. |
| M0-T05 | Configure Docker and Compose | Application services run through reproducible container configuration; runtime secrets remain external to images. |
| M0-T06 | Evaluate, approve, provision and secure hosting infrastructure | Approve the topology before provisioning: eligibility, terms, runtime compatibility, capacity, network/storage, backups and itemized costs. Preview: verify authenticated access, direct-origin denial of unauthorized application requests, synthetic-only isolation, runtime secret protection and $0 safeguards. Governed staging: verify infrastructure-level ingress restriction and private PostgreSQL access. After provisioning, verify SSH access controls, firewall rules and server hardening on self-managed hosts. On managed platforms, verify approved, testable controls that provide equivalent protection for each applicable check. Record separate acceptance and unresolved blockers. |
| M0-T07 | Configure continuous integration | Applicable linting, type checking, tests, builds and initial security checks pass automatically. |
| M0-T08 | Configure continuous deployment and deploy staging | Controlled deployment succeeds; HTTPS, restricted staging access, migrations and health checks verified. Before persistent hosted data, verify basic monitoring, protected off-server backups and recovery/rollback arrangements. Any preview deployment is a separate synthetic-only increment with its own authorization, revision, smoke tests, migration and rollback evidence. Preview evidence does not close governed staging. |

**Dependencies:** Approved implementation plan, repository instructions and reusable development skill.

**Additional conditions:**

- Protect staging through infrastructure-level access restrictions before application authentication becomes available.
- Separate development, test and staging credentials and data.
- Establish basic database backups with protected off-server storage.
- Verify initial recovery and deployment rollback procedures.
- Require private PostgreSQL connectivity for governed staging and production. Do not expose their databases directly to the public internet.
- The synthetic-only development preview requires separate owner approval before provisioning. If its database endpoint is public, verify TLS certificate and hostname validation, least-privilege database roles, server-side-only connectivity and isolated runtime credentials. Verify authenticated preview access, rejection of unauthorized direct API requests and $0 safeguards before routine use. Preview checks do not satisfy governed-staging acceptance.
- Do not provision unnecessary paid resources.

**Milestone closure:** Working governed-staging application with verified frontend, backend and database connectivity, automated CI/CD and documented operational procedures. M0-T06 and governed M0-T08 remain blocked while the required ingress boundary, private PostgreSQL and applicable independent backup/recovery are unverified. The preview does not close M0.

**Independent work:** M0-T07 can proceed through local workflow authoring and checks. A hosted CI run requires the usual repository authorization, and its observed evidence is still required for task completion. M0-T06 preview evaluation may proceed in parallel. Preview deployment under M0-T08 requires approval, relevant M0-T06 controls and M0-T07 evidence. Local identity, curriculum, assessment and MCP increments may proceed at their own verified dependency gates. Neither preview nor local evidence waives required staging verification.

### M1. Identity, Authorization and Shared Foundations

**Objective:** Establish secure account management and reusable application foundations.

| Task | Implementation scope | Acceptance criteria |
| --- | --- | --- |
| M1-T01 | Select and integrate authentication solution in two gated stages | M1-T01A: approve single identity ownership, session validation across runtimes, expiry, revocation, suspension, recovery, MFA, cookie/CSRF/CORS and identity propagation contract. M1-T01B: integrate only the approved solution and verify independent backend identity checks; reject untrusted headers. Plan delegated MCP authorization against the same authoritative identity during M1-T01A. Keep vendor and activation decisions in M6-T12A. |
| M1-T02 | Implement account lifecycle | Registration, email verification, login, logout, recovery, profile management, session revocation and suspension enforcement work. |
| M1-T03 | Implement roles and authorization | Approved operation/resource permission matrix enforced by backend and scoped queries; revocation and independent access restrictions take effect; applicable approval checks use early M2 foundations. |
| M1-T04 | Implement staff access and administrative security | Staff permissions, MFA, revocation, applicable confirmation and abuse controls verified; privileged operations audited using early M2-T07. |
| M1-T05 | Establish shared API contracts | Validation, error responses, pagination, correlation identifiers and generated frontend types remain consistent; durable async acceptance, scoped status polling and cancellation semantics are shared where applicable. |
| M1-T06 | Implement application shell and navigation | Public, participant and staff interfaces provide authorized, responsive and accessible navigation. |
| M1-T07 | Implement policy and configuration management | Versioned configurations support validation, approval, activation, effective dates, compatibility and historical references using early M2-T06/T07; stale approval cannot authorize changed policy; restore compatible prior configurations safely. |
| M1-T08 | Establish privacy and account management foundations | Account access, correction, suspension, versioned consent/policy acceptance, authorized export, retention and eligible deletion workflows enforce approved policies; verify artifact/provider/derived data cleanup and backup erasure controls before applicable production processing. No deletion completion claim with unresolved cleanup. |
| M1-T09 | Establish private artifact management | Approved storage adapter supports authorized upload and retrieval, type/size and integrity validation, private access, durable finalization, interrupted upload recovery and orphan cleanup; unauthorized and incomplete artifacts are rejected. |

**Dependencies:** M0; approved authentication/session and applicable authorization contracts. M1-T01A is a decision task and may run before selection; M1-T01B and dependent identity work must wait for approval. M1-T09 requires an approved storage decision before provider-dependent work.

**Early increments:** See Section 10.1 for audit and approval prerequisites.

**Milestone closure:** Authorized users can securely access the deployed application, and unauthorized operations are rejected.

### M2. Workflow and Operational Foundations

**Objective:** Establish durable academic and business workflow execution.

| Task | Implementation scope | Acceptance criteria |
| --- | --- | --- |
| M2-T01 | Select and integrate persistent task processing library in two gated stages | M2-T01A: evaluate and approve durable registration, atomic claiming, leases or equivalent ownership, scheduling, interruption recovery, bounded retries and graceful shutdown; M2-T01B: integrate approved library without duplicating authoritative business workflow state. Select the worker hosting topology during M2-T01A. |
| M2-T02 | Implement domain events and transactional outbox | Domain changes and associated events persist atomically. |
| M2-T03 | Implement workflow execution | Approved workflow/task states, transition guards, sequential/conditional/independent dependencies, schedules, missed-run behavior, cancellation and mandatory approvals verified; completion requires all mandatory tasks; authorized assignment, handoffs, validation, pause/resume, cancellation, blocked states and recovery are traceable. |
| M2-T04 | Deploy persistent worker | Worker processes tasks independently of website traffic and recovers after restart. Verify approved capacity, quotas and costs before enabling worker-dependent functionality. |
| M2-T05 | Implement idempotency and failure recovery | Atomic claims, ownership/fencing, stale-worker rejection, scoped idempotency keys and transaction/outbox constraints prevent duplicate effects; crash-after-dispatch and timeout tests verify reconciliation before consequential repetition. |
| M2-T06 | Implement human approval mechanism | Reuse early M1 increment; records bind authorized human decisions to action, evidence, version, policy and validity; concurrent decisions allow one authoritative outcome, stale approvals fail, human-only decisions cannot be impersonated by AI; route pending requests and follow-up to authorized humans. |
| M2-T07 | Establish audit infrastructure | Reuse early M1 increment; consequential and rejected protected actions are attributable, append-oriented, scoped and protected from ordinary modification. |
| M2-T08 | Implement notification infrastructure | Approved events, recipients, schedules, preferences and essential/optional rules govern in-app and email delivery; durable identity and delivery state are separate, duplicates prevented internally, unknown provider delivery reconciled or escalated, underlying operation preserved. |
| M2-T09 | Establish operational monitoring | Worker health, failed tasks, queue backlog, abandoned work and operational incidents are observable. |

**Dependencies:** M1 foundations; approved persistent task processing library and workflow contracts before dependent execution. M2-T01A may evaluate candidates before selection. Reuse early approval/audit increments without requiring the full M1 milestone to precede those increments. Select email provider and approve event/recipient rules before corresponding delivery implementation.

**Milestone closure:** Deployed workflows survive restarts, support authorized approvals and handle duplicate events and failures without corrupting business state.

### M3. AI Execution and Context Engineering

**Objective:** Establish controlled, reusable AI execution infrastructure.

| Task | Implementation scope | Acceptance criteria |
| --- | --- | --- |
| M3-T01 | Implement AI capability registry | Versioned capability contracts define instructions, models, tools, authority and execution limits; authorized review, evaluation, activation, restriction, suspension and retirement are version-bound. |
| M3-T02 | Implement provider integrations and execution gateway | Approved provider configurations operate through a controlled gateway; real metered requests require M3-T09 reservations before dispatch, with synthetic adapters permitted for local tests. |
| M3-T03 | Implement structured output validation | Invalid or unauthorized AI outputs cannot trigger consequential operations. |
| M3-T04 | Implement context assembly | Relevant, authorized and version-appropriate context with source references is assembled within defined limits; conflicting or missing authoritative information triggers clarification or escalation. |
| M3-T05 | Implement knowledge management and retrieval | Approved knowledge supports controlled ingestion, provenance, retrieval, versioning and withdrawal; failed required processing blocks activation; no mandatory context cache or vector retrieval. |
| M3-T06 | Implement contextual memory | Scoped summaries and persistent records preserve authority, privacy and learner isolation; generated summaries remain non-authoritative and retention/withdrawal rules apply. |
| M3-T07 | Implement controlled tool execution | Registered tools enforce schemas, permissions, approvals and execution limits; validate authoritative results, protect credentials, audit invocations and classify failures. |
| M3-T08 | Implement AI workflow orchestration | AI reasoning and handoffs integrate with persistent workflows without bypassing domain authority. |
| M3-T09 | Implement AI usage and budget management | Track all applicable metered and committed costs, including free-tier quotas; atomically reserve conservative liabilities before dispatch, reconcile unknown usage, enforce priorities/limits and distinguish estimated from confirmed costs; no unauthorized paid consumption. |
| M3-T10 | Establish AI evaluation infrastructure | Versioned datasets, deterministic checks, human reference decisions, human feedback, capability-specific release and regression evaluations, quality monitoring and history are supported. |
| M3-T11 | Implement AI security and recovery | Adversarial prompts, unauthorized retrieval and tool requests are denied; shared outbound controls reject SSRF, unsafe DNS resolutions, redirects and metadata access (TD 10.6); provider outages degrade safely; suspended or superseded configurations cannot initiate protected actions even from in-flight results. |

**Dependencies:** M1 and M2; approved provider terms and applicable execution contracts.

**Additional conditions:**

- No capability may bypass independent authorization or applicable approval requirements.
- Real metered execution, including applicable free-tier quota consumption, must remain disabled until applicable budget and resource controls are established. Use synthetic providers for development until then. Implement the minimum M3-T09 reservation contract before real provider dispatch in M3-T02; extend it as integrations are added.
- Retrieval techniques must be justified by actual capability requirements.
- Individual AI roles are implemented alongside their respective academic and business domains.

**Milestone closure:** A controlled AI capability operates successfully in staging with verified authorization, context, outputs, accounting, evaluation and recovery behavior.

### M4. Marketing, Admissions and Enrollment

**Objective:** Support prospective learners through authorized enrollment.

| Task | Implementation scope | Acceptance criteria |
| --- | --- | --- |
| M4-T01 | Implement public program website and acquisition intake | Approved program information, eligibility and credential status visible; interest registration, confirmation, acquisition attribution and application pathways work. |
| M4-T02 | Implement marketing content and inquiry management | Approved information or escalation supports inquiries; drafts, review, approval, scheduled publication, withdrawal, consent/unsubscribe and acquisition reporting supported for approved pilot channels. |
| M4-T03 | Implement application management | Applicants save drafts, submit immutable application versions and view status; later changes cannot silently alter the version under decision. |
| M4-T04 | Implement baseline assessment infrastructure | Entry assessments produce attributable, appropriately verified evidence. |
| M4-T05 | Implement admissions evaluation | Approved eligibility checks, verified prior competence and evidence-grounded AI recommendations support human-only admission decisions; reasons and next steps communicated; stale-version decisions rejected. |
| M4-T06 | Implement preparation and reassessment pathways | Applicants who do not meet entry requirements receive appropriate preparation and reassessment options. |
| M4-T07 | Implement free enrollment, activation and onboarding | Authorized activation requires approved admission and applicable conditions, creates at most one enrollment per approved opportunity, pins the applicable curriculum version, records access dates and accepted policies without payment, and initiates orientation, environment preparation and the authorized initial pathway. |
| M4-T08 | Implement enrollment lifecycle | Approved deferral, withdrawal, extension, reinstatement and expiry rules govern the access clock, pending work and record visibility; independent restrictions remain effective until separately resolved; academic history preserved. |

**Dependencies:** M1–M3; approved baseline assessment materials and applicable trusted assessment foundations.

**Early increments:** Apply Section 10.1 to baseline assessment, onboarding and initial publication. Admission approval and enrollment activation remain separate commands.

**Milestone closure:** Eligible applicants can complete admissions and activate free enrollment without bypassing academic or authorization requirements.

### M5. Curriculum Management and Publication

**Objective:** Establish authoritative academic content management.

| Task | Implementation scope | Acceptance criteria |
| --- | --- | --- |
| M5-T01 | Implement curriculum and competency data model | Versioned programs, phases, modules, units, objectives, competencies, workload, prerequisites and applicable milestones represented; missing references and circular prerequisites rejected or reported before publication. |
| M5-T02 | Establish content repository and formats | Version-controlled materials and manifests support validated ingestion. |
| M5-T03 | Implement content authoring workflow | Authorized authors create and revise drafts, reuse versioned resources, record provenance, preview learner-facing content and submit for review; AI drafts remain unapproved. |
| M5-T04 | Implement academic and technical QA | Validate objective/competency alignment, prerequisites, reference resources, technical examples, accessibility, assessment specifications and mandatory readiness requirements; record review evidence and actionable correction requests. |
| M5-T05 | Implement publication and version management | Only authorized, approved versions with satisfied readiness requirements may be scheduled/published; changed content invalidates stale approval; independent review rules enforced; historical assignments remain pinned. |
| M5-T06 | Implement content correction, withdrawal and controlled transitions | Defective content can be restricted, corrected or withdrawn; impact analysis identifies affected learners, objectives and assessments; approved curriculum migrations preserve achievements and history and communicate material changes. |
| M5-T07 | Implement learner content delivery | Authorized learners access approved lightweight and downloadable materials, contextual navigation and feedback reporting; content/activity versions and access boundaries preserved. |
| M5-T08 | Implement curriculum administration | Staff can inspect publication status, missing competency coverage, production progress, delivery capacity, readiness blockers, dependencies and outstanding reviews. |

**Dependencies:** M1–M3; approved academic design and content formats.

Reuse early M5 increments; assessment-bearing publication requires Section 10.1 readiness gates.

**Milestone closure:** An approved curriculum unit progresses from version-controlled source through QA and publication to learner access.

### M6. Learning, Mentoring, Simulations and Engagements

**Objective:** Deliver the practical, AI-augmented learning experience.

| Task | Implementation scope | Acceptance criteria |
| --- | --- | --- |
| M6-T01 | Implement learner workspace, pathways and learning plans | Workspace exposes eligible activities, prerequisites, verified progress, pending assessments, availability, restrictions and next actions; explainable learning plans use learner availability and remaining workload with assumptions and limitations disclosed; deterministic eligibility checks before AI recommendations are presented or applied. |
| M6-T02 | Implement learning activity management and engineering exercises | Approved exercises specify problems, constraints and expected outcomes; suitable focused browser practice supported; attempts, versions, completion and resumable progress remain independent of competency decisions. |
| M6-T03 | Implement AI instructor | Provides curriculum-grounded explanations within applicable assistance modes. |
| M6-T04 | Implement AI engineering mentor | Provides engineering guidance without bypassing independent assessment restrictions. |
| M6-T05 | Implement simulation infrastructure | Authorized staff register, configure, preview and verify approved versioned focused simulations that support defined states, actions, failures, reset, explanations and evidence capture; server validates consequential transitions and browser-generated evidence is untrusted without independent verification. |
| M6-T06 | Implement engagement management | Authorized staff manage engagement definitions, scenario resources and events; isolated individual engagements pin approved scenario versions and support milestones, stakeholder interactions, controlled events, decisions, reviews and deliverables; concurrent transitions cannot corrupt state. |
| M6-T07 | Implement AI client and stakeholder simulation | Authorized staff manage and preview stakeholder definitions; simulated stakeholders remain consistent with approved facts, knowledge boundaries and authority. |
| M6-T08 | Implement repository integration | Authorized repositories and exact revisions associated with work; preserve required source snapshots through M7-T04 and M1-T09 when commit access may disappear. |
| M6-T09 | Establish engineering environment guidance | Learners receive verified local tool setup, onboarding, troubleshooting and readiness instructions; local self-reports do not establish competency. |
| M6-T10 | Implement learning accessibility requirements | Essential activities support accessible alternatives, resumable interaction, constrained connectivity, interruption messages and appropriate next steps. |
| M6-T11 | Implement progressive engineering capabilities (E) | Before the applicable activities, provide approved brownfield resources, controlled enterprise services, deployment practice and operational evidence, client acceptance and handover; reuse M6-T06/T08 and M7 evidence mechanisms. Not required for pilot closure unless mandated by approved pilot scope. |
| M6-T12 | Deliver the MVP external learning interface in gated increments (P) | M6-T12A–D below deliver FR-LWS-05 in the existing architecture. Verify the complete web cycle and the full listed pilot capability set in one approved external client before M9-T10. |

**Dependencies:** M3 and M5; applicable assessment foundations, approved AI capability contracts, engagement specifications and simulation definitions.

Apply Section 10.1 for competency and assistance prerequisites. Introduce professional communication, decision documentation, FR-DEV-01 and portfolio evidence in applicable pilot activities. M6-T11 remains progressive unless required by the approved pilot slice.

**Milestone closure:** A learner completes approved learning activities, receives controlled AI assistance and participates in an individual simulated business engagement.

**M6-T12 external interface increments**

| Increment | Dependencies and acceptance evidence |
| --- | --- |
| M6-T12A — Client and contract feasibility | After the relevant M1-T01A identity decision, evaluate Codex first for technical integration and Claude first for conversational learning. ChatGPT and Claude Code remain candidates. Routine documentation research requires no separate authorization. Obtain applicable authorization for live compatibility tests and use synthetic data. Verify client transport, delegated identity, permission and consent interactions, accessibility, data processing and cost. Approve the client, tool allowlist, assistance boundaries and test contract before integration. |
| M6-T12B — Read-only interoperability | Use M1-T01B/T03, pilot M5-T07/M6-T01 and the M7-T12 assistance contract. Verify authorized curriculum/pathway reads, request scoping, cross-learner denial, credential expiry and revocation, and continuity back to the web. This is an internal increment. |
| M6-T12C — Interactive learning and practice | Add tutoring, mentoring, stakeholder interactions, guided exercises and permitted hints, simulations and engagement work through the applicable M3 capabilities, M6-T02–T07, M6-T09/T10 and M7-T12. Use M6-T08 where repository evidence is required. Verify bounded tool use, server-enforced modes, persistent authorized transitions and recovery across interfaces. Worker-dependent activation requires M2-T04. |
| M6-T12D — Evidence, feedback and entire cycle | Use M1-T09, M7-T04/T05/T08–T12 and M8-T01 for supported learner-confirmed submissions, authoritative assessment feedback, competencies, progress and remediation. Verify learner confirmation and that a tool cannot assert it, provenance, duplicate retries, version consistency, all FR-LWS-05 functions in the same selected client, and the complete web route with connectivity to external clients disabled. Verify no independent assessment or academic authority is exposed. M9-T02/T03/T04/T07 verify the deployed release slice. |

Implement available increments locally as their prerequisites are met. M6 can close its applicable learning slice with M6-T12D still outstanding. M7 consumes the applicable learning and evidence contracts without depending on completion of M6-T12D. All increments, governed deployed verification and explicit activation approval are required at the pilot gate.

### M7. Assessment, Competency and Academic Progression

**Objective:** Establish trustworthy academic verification and progression.

| Task | Implementation scope | Acceptance criteria |
| --- | --- | --- |
| M7-T01 | Implement assessment definitions and rubrics | Versioned assignments, instructions, evidence requirements, criteria, weights, mandatory conditions, assistance modes and competency mappings supported; readiness validation protects restricted materials and preserves version history. |
| M7-T02 | Implement trusted assessment execution adapter | Approved threat model and provider selection precede dependent implementation; submit/status/cancel/reconcile supported with trusted provenance and bounded execution; adversarial isolation, credential protection and cleanup verified before any untrusted code execution. |
| M7-T03 | Implement runtime profiles and verification specifications | Approved environments enforce applicable execution limits and verification rules; versioned specifications and controlled reference cases map checks to criteria. |
| M7-T04 | Implement submission and evidence management | Validate and preserve durable evidence before acceptance; atomically register acceptance and verification work. Immutable manifests pin exact revisions, rubric, verification and assistance policy versions; authorized reuse, history and interruption recovery verified (TD 9.4–9.7). |
| M7-T05 | Implement deterministic verification | Trusted results independently validated and uniquely linked to exact submissions/specifications; duplicates and late callbacks cannot overwrite decisions; infrastructure failures preserve accepted evidence without penalty. |
| M7-T06 | Implement AI assessment reviewer | Qualitative evaluation produces structured, evidence-grounded provisional recommendations. |
| M7-T07 | Implement assessment calibration | Report representative reference dataset, case distribution, false passes/failures, sample size, weighted score error and missed critical failures; restrict/suspend failing configurations; restricted operation alone does not satisfy PIL-15. |
| M7-T08 | Implement authorized assessment decisions | Deterministic scoring, actionable criterion-level feedback and mandatory criteria remain binding; authorized decisions, competency updates and events use coordinated transactions by default; approved versioned asynchronous alternatives fail closed until consistent, including under concurrency; corrections preserve history and cannot bypass invariants. |
| M7-T09 | Implement competency and progression in pilot and progressive increments | Pilot: authoritative competencies, verified prior competence, prerequisite evaluation, unlocks and explanations. E: formal cumulative progression gates and integrated requirements before applicable activities. Activity completion and scores never independently award competence. |
| M7-T10 | Implement remediation and reassessment | Targeted remediation, readiness-based equivalent reassessment and repeated-failure escalation preserve attempt history, unrelated access and verified achievements. |
| M7-T11 | Implement appeals, accommodations, academic oversight and corrections | Authorized reviews and corrections preserve standards/history; staff review queues show evidence and quality; defect impact traces affected decisions, competencies and dependent progression, with controlled re-verification and no new decisions based on known-invalid evidence pending review. |
| M7-T12 | Implement academic integrity and assistance controls | Enforce approved modes across interfaces, retrieval, tools and direct APIs; record material AI assistance, support independent challenges and human investigations; no claim to prevent external AI use. |

**Dependencies:** Section 10.1 governs early and remaining assessment work. Reuse verified increments. Infrastructure failures must not count as academic failures.

**Milestone closure:** A learner submits work, receives trusted verification and an authorized academic decision, and progresses or enters remediation according to approved policy.

### M8. Learner Success, Support and Administration

**Objective:** Support individual learner success and manageable operational workload.

| Task | Implementation scope | Acceptance criteria |
| --- | --- | --- |
| M8-T01 | Implement learner progress indicators | Indicators use authorized evidence, approved policies, expiry and evaluation time; compare learning plans, remaining workload/access and reported barriers; conditional completion estimates disclose assumptions and uncertainty. |
| M8-T02 | Implement intervention workflows | Approved inactivity and repeated-failure thresholds trigger proportionate, explainable interventions; approved case identity, recurrence, recipient scope, reopening, policy versions and communication frequency prevent duplicate or excessive contact. |
| M8-T03 | Implement intervention follow-up | Interventions support assignment, acknowledgement, review, follow-up, escalation, closure and reopening; outcomes reflect evidence rather than message delivery alone. |
| M8-T04 | Implement learner support management | Support requests, evidence and response history are visible to authorized actors; cases can be routed, assigned, escalated, resolved, reopened and receive feedback. |
| M8-T05 | Implement AI support and personalized learner success capabilities | Authorized contextual assistance, supplementary resources, alternative explanations, interruption continuation plans and explainable recommendations preserve mandatory requirements and escalate consequential cases. |
| M8-T06 | Implement administrative operations workspace | Staff inspect authorized review/approval/intervention queues, priority, tasks, incidents, risks, dependencies and exceptions; record assignments, mitigation, correction and resolution; navigate authorized records and contextual evidence; enforce scoped access. |
| M8-T07 | Implement operational and academic reporting | Reports distinguish verified records, estimates and unresolved outcomes; include acquisition, academic readiness, assessment quality, learner success, support, workflow, delivery capacity and governance measures as applicable. |
| M8-T08 | Implement founder workload and resource reporting | Support effort, intervention workload, review demand and operating costs are measurable. |

**Dependencies:** Applicable M2–M7 capabilities; approved intervention thresholds and support policies.

**Milestone closure:** Learner difficulties and support requests produce actionable, authorized workflows without unnecessary manual monitoring.

### M9. Integrated Pilot Readiness

**Objective:** Verify readiness for a controlled four-week free pilot.

| Task | Implementation scope | Acceptance criteria |
| --- | --- | --- |
| M9-T01 | Integrate initial curriculum | Approved Weeks 1–4 content, activities, assessments, simulations and applicable E1 materials are published. |
| M9-T02 | Execute end-to-end academic and operational verification | Admission, enrollment, onboarding, learning, assessment, progression, remediation, support, interventions, marketing, publication and notification scenarios pass applicable PRD 10.6 assertions. Verify all FR-LWS-05 journeys in one selected external client, the web-only cycle and cross-interface continuity. |
| M9-T03 | Complete integrated AI release evaluation | Activated configurations pass applicable evaluations, integrated authority boundaries and mandatory academic calibration; restrictions do not waive required release conditions. Verify learning capability evaluations through the selected external client where the interface affects behavior. |
| M9-T04 | Complete security and privacy verification | Authorization, data protection, assessment isolation and consequential action controls pass. Verify delegated access, provider data limits, evidence confirmation, prohibited academic operations and assistance bypass denial across interfaces. |
| M9-T05 | Complete performance and reliability verification | Approved pilot workload and service objectives are evaluated under defined conditions. |
| M9-T06 | Verify backup and recovery | Timed actual isolated database/artifact/academic version restoration, erasure reapplication, workflow reconciliation and consistency checks meet approved RTO/RPO; ordinary crashes preserve acknowledged work. |
| M9-T07 | Conduct integrated UI/UX and accessibility audit | Essential journeys satisfy applicable usability, responsiveness and accessibility requirements. Verify the standalone web journey and selected external client for the applicable accessible pilot activities and handoffs. |
| M9-T08 | Review infrastructure and operating costs | Verify actual costs, quotas, worker availability, terms and itemized projected pilot expenditure; test concurrent resource reservations, unknown consumption and exhaustion/degradation behavior. |
| M9-T09 | Prepare production environment | Isolated production configuration, deployment, monitoring and operational runbooks are ready. |
| M9-T10 | Conduct pilot release review | All PIL-01 through PIL-25 conditions and applicable P/P+ and NFR evidence verified; participation notices, support arrangements, pilot evaluation method and founder approval recorded; no public enrollment without separate launch authorization. Require all M6-T12 increments and governed deployed FR-LWS-05 evidence, plus approved client activation. A synthetic preview or read-only increment cannot satisfy this gate. |

**Dependencies:** All applicable pilot capabilities from M0–M8.

Apply Section 20 and PRD 10.5–10.9; M9-T10 verifies all mandatory pilot gates, including zero observed critical integrity violations or unauthorized consequential actions, zero unresolved critical security defects/incidents, approved support/privacy policies and incident procedures. PE-T01 precedes M9-T10. Integrated evaluation supplements earlier verification; E/C work outside the approved pilot slice is not required.

**Milestone closure:** Technical and academic readiness for a controlled pilot involving 5–10 selected learners.

Actual learner enrollment requires separate pilot launch authorization.

### Pilot operation and evaluation work package (PE)

**Objective:** Deliver the authorized four-week pilot and evaluate actual learning and operating outcomes before commercial enrollment decisions.

| Task | Implementation scope | Acceptance criteria |
| --- | --- | --- |
| PE-T01 | Approve pilot evaluation method | Before M9-T10 and launch, owner and academic administration approve baseline/post-pilot independent competency measures, workload, assessment reliability, AI/simulation quality, usability, support, reliability, actual cost and commercial-interest evidence, collection method using existing authoritative records and operational metrics, and go/no-go criteria. No invented success thresholds. Approve measures for business reasoning, practical application, engineering judgment, retention, continuity, accessibility and perceived value beyond standalone AI tutoring. Keep external use optional. |
| PE-T02 | Deliver authorized pilot | Following M9 and separate launch approval, 5–10 selected learners receive the four-week program; record participation, progress, difficulties, incidents and authorized interventions. |
| PE-T03 | Evaluate academic and learner outcomes | Compare baseline and post-pilot independent performance, verified competencies, workload, assessment reliability, AI quality, simulation transfer and learner feedback. Compare business reasoning, practical application, engineering judgment and retention using the approved evaluation method. Record interface continuity and accessibility. Disclose missing evidence and uncertainty. |
| PE-T04 | Evaluate operational and commercial evidence | Review actual expenditure, per-learner costs, founder workload, support demand, availability/recovery, content capacity and willingness to pay; distinguish interest from actual purchasing demand. Record perceived value beyond standalone AI tutoring. Report observed evidence within the small cohort without claiming causal superiority. |
| PE-T05 | Close pilot and record decision | Document findings, material defects, corrective actions, owners, dependencies and owner go/no-go decision; do not authorize paid enrollment until COM-01 through COM-11 are satisfied. |

PE-T01 may proceed before M9 closes. PE-T02 through PE-T05 require the applicable preceding approval and evidence. Pilot evaluation is not a new technical architecture milestone; it is a release-stage work package.

### M10. Commercial Enrollment and Financial Operations

**Objective:** Enable controlled paid program delivery.

| Task | Implementation scope | Acceptance criteria |
| --- | --- | --- |
| M10-T01 | Implement commercial policy configuration | Approved tuition, currency, installment, refund, grace-period, restriction and allocation/reversal policies versioned; agreements and amendments traceable. |
| M10-T02 | Integrate payment provider | Approved provider supports secure initiation, authenticated webhook acceptance and independent authoritative settlement; verify merchant/account, reference, currency and amount; mismatches and unknown outcomes routed to reconciliation. |
| M10-T03 | Implement financial records | Obligations, transactions, allocations and balances use integer minor units/currency, immutable financial entries and atomic locked allocation; concurrent payments cannot over-allocate; preserve agreement history. |
| M10-T04 | Implement payment reconciliation | Duplicate and out-of-order callbacks, concurrent payments, delayed settlement, partial/excess/incorrect payments, timeouts and unknown outcomes tested; reconcile before consequential repetition. |
| M10-T05 | Implement refunds and disputes | Authorized refunds, disputes, chargebacks and reversals preserve original financial entries, documented approval and reconciliation; retries cannot duplicate effects. |
| M10-T06 | Implement financial access management | Verified settlements and restrictions follow approved policy; financial resolution cannot remove unrelated restrictions or erase academic records; duplicate activation prevented. |
| M10-T07 | Implement commercial administration and reporting | Authorized staff manage exceptions and reports; learners access receipts, payment history, outstanding obligations, reminders and applicable agreement records. |
| M10-T08 | Complete commercial readiness verification | Verify COM-01 through COM-11 including pilot findings, payment failure/concurrency/security tests, provider/legal terms, 16 weeks of validated curriculum, capacity, commitments and owner authorization. |

**Dependencies:** Applicable foundations, approved commercial policies and provider/operation contracts. Independent commercial engineering may proceed earlier only with owner prioritization and satisfied dependencies. M10-T08 and commercial launch require PE-T05 findings and owner decision; unrelated progressive academic work is not blocked.

Commercial readiness follows Sections 6.3 and 20.2, including approved commercial service and support commitments and verified financial/operational feasibility.

**Milestone closure:** Paid enrollment and financial operations are ready for an explicitly authorized commercial launch.

### M11. Professional Development, Final Defense and Certification

**Objective:** Complete the learner lifecycle through graduation and professional development.

| Task | Implementation scope | Acceptance criteria |
| --- | --- | --- |
| M11-T01 | Implement professional development workspace | Learners manage professional materials, career preparation and entrepreneurship activities. |
| M11-T02 | Implement portfolio and case study management | Portfolio claims reference verified evidence and distinguish simulated from real business outcomes. |
| M11-T03 | Implement interview and professional preparation | Approved practice, feedback and review activities are supported. |
| M11-T04 | Implement final defense management | Eligibility, scheduling, assessment evidence and authorized human decisions are recorded. |
| M11-T05 | Implement graduation eligibility | All applicable competencies, gates, engagements and academic requirements are independently verified. |
| M11-T06 | Implement credential and transcript issuance | Authorized issuance checks academic eligibility separately from financial issuance conditions and creates unique, attributable credentials and academic transcripts. |
| M11-T07 | Implement credential verification and correction | Controlled verification, correction and revocation preserve privacy and historical integrity. |
| M11-T08 | Implement graduate access and outcomes | Approved post-graduation access, support and voluntary outcome reporting are supported. |
| M11-T09 | Complete full program lifecycle verification | Complete learner journeys and applicable graduation requirements pass integrated verification. |

**Dependencies:** Applicable academic capabilities, approved credential policies and applicable curriculum readiness.

Professional communication, portfolio development, engineering decision documentation and career preparation are introduced throughout the curriculum.

Applicable portions of M11 may be implemented earlier when required by learner progression or commercial readiness.

Certification must not be activated before all applicable academic, operational and issuance conditions are satisfied.

**Milestone closure:** Complete learner lifecycle and graduation capabilities satisfy applicable requirements.

## 6. Curriculum Production

Curriculum production follows the approved Program Design.

Repository-based academic production may begin before platform-based authoring capabilities are available.

| Task | Deliverable | Acceptance criteria |
| --- | --- | --- |
| CP-T01 | Curriculum mapping | Units, objectives, competencies, prerequisites and assessments are mapped. |
| CP-T02 | Content standards and templates | Consistent lesson, activity, simulation and assessment formats are established. |
| CP-T03 | Reference implementations | Code examples and engineering solutions are technically verified. |
| CP-T04 | Initial four-week curriculum | Complete pilot learning materials, exercises and applicable assessments are produced and validated. |
| CP-T05 | Remaining foundations curriculum | Weeks 5–8 satisfy applicable academic readiness criteria. |
| CP-T06 | Full-stack curriculum | Weeks 9–20 satisfy applicable academic readiness criteria. |
| CP-T07 | Enterprise engineering curriculum | Weeks 21–28 satisfy applicable academic readiness criteria. |
| CP-T08 | Applied AI curriculum | Weeks 29–36 satisfy applicable academic readiness criteria. |
| CP-T09 | Deployment and operations curriculum | Weeks 37–40 satisfy applicable academic readiness criteria. |
| CP-T10 | Capstone curriculum | Weeks 41–48 and independent capstone scenarios satisfy applicable academic readiness criteria. |
| CP-T11 | Professional development materials | Career preparation, interviews, portfolios and entrepreneurship activities are aligned with academic objectives. |
| CP-T12 | Curriculum maintenance | Learner feedback, defects and technical changes support controlled, versioned improvements. |

CP-T05 through CP-T10 are production work packages and must be divided into manageable units. Confirm week allocations against the approved Program Design before authoring. Deliver Weeks 9–16 within CP-T06 before commercial readiness; Weeks 17–20 may follow only under the approved production schedule and accelerated-learner safeguards.

### 6.1 Academic Production Workflow

1. Define learning objectives and competency mappings.
2. Develop explanations, examples and practical activities.
3. Develop assessments and verification specifications.
4. Perform technical QA.
5. Perform educational and accessibility QA.
6. Obtain academic approval.
7. Publish the approved version.
8. Evaluate outcomes and improve through controlled revisions.

AI may assist with production and review but cannot independently approve or publish academic content.

### 6.2 Academic Production Definition of Done

Academic deliverables must satisfy applicable conditions:

- Learning objectives and competencies mapped.
- Prerequisites and expected workload reviewed.
- Technical examples executed and verified.
- Practical activities aligned with intended outcomes.
- Assessment criteria and reference evidence established.
- AI assistance modes defined.
- Scenario and stakeholder consistency verified.
- Accessibility reviewed.
- Academic approval recorded.
- Version and publication status recorded.

### 6.3 Curriculum Readiness

| Release | Required curriculum readiness |
| --- | --- |
| Free pilot | Weeks 1–4 validated and approved |
| Commercial launch | At least 16 weeks validated, with approved remaining production schedule and accelerated learner safeguards |
| Progressive delivery | Applicable materials approved before learners require them |
| Full program completion | All applicable academic and graduation requirements available and validated |

No learner should progress into an unavailable or unvalidated required academic pathway.

## 7. Engagement and Simulation Production

| Task | Deliverable | Acceptance criteria |
| --- | --- | --- |
| ENG-T01 | Engagement authoring standards | Scenario facts, stakeholder roles, constraints, deliverables and acceptance criteria defined. |
| ENG-T02 | E1: Wholesale order-to-fulfillment | Validate the approved Weeks 1–4 foundational scenario and milestone for pilot; remaining Weeks 5–20 challenges delivered before applicable learner activities. Confirm scope against Program Design. |
| ENG-T03 | E2: Enterprise onboarding and AI operations | Brownfield systems, integration, workflow automation and applied AI challenges covering Weeks 21–40 are validated. |
| ENG-T04 | E3: Independent FDE capstone | Unfamiliar business scenarios requiring independent engineering judgment are validated. |
| ENG-T05 | Simulation specifications | Inputs, states, actions, outcomes, failure conditions, reset behavior and evidence are defined. |
| ENG-T06 | Stakeholder specifications | Stakeholder knowledge, authority, expectations and interaction boundaries remain consistent. |
| ENG-T07 | Engagement quality assurance | Business consistency, technical feasibility, assessment alignment and accessibility are verified. |

Engagements must expose learners to realistic business problems, changing requirements, incomplete information, technical constraints and engineering trade-offs.

Simulated outcomes must not be represented as verified real-world business impact.

Engagements must support independent engineering judgment rather than reproduce step-by-step tutorial projects.

## 8. Academic Assessment Production

| Task | Deliverable | Acceptance criteria |
| --- | --- | --- |
| AP-T01 | Baseline assessment | Entry competency, preparation and reassessment requirements are defined. |
| AP-T02 | Assessment specifications | Objectives, instructions, evidence and applicable assistance modes are defined. |
| AP-T03 | Rubrics and scoring criteria | Weighted criteria, mandatory conditions and competency mappings are established. |
| AP-T04 | Reference solutions and verification cases | Expected behavior, edge cases and trusted verification specifications are validated. |
| AP-T05 | Formative assessments | Applicable learning difficulties and misconceptions can be identified. |
| AP-T06 | Independent practical assessments | Learners demonstrate competence without prohibited assistance. |
| AP-T07 | Engagement assessments | Engineering implementation, business understanding, design and professional judgment are evaluated. |
| AP-T08 | Progression gate assessments | G01–G06 evaluate approved cumulative competency targets. |
| AP-T09 | Remediation and reassessment materials | Targeted remediation and equivalent reassessment opportunities are established. |
| AP-T10 | AI assessment calibration datasets | Human reference decisions and deterministic expected results are established. |
| AP-T11 | Final defense materials | Approved defense structure, unfamiliar exercises and evaluation criteria are prepared. |
| AP-T12 | Assessment quality assurance | Validity, consistency, integrity, accessibility and technical correctness are verified. |

Assessment activation requires approved specifications, rubrics, evidence requirements, applicable assistance modes and verification mechanisms.

Where trusted execution is required, the execution boundary must be verified before activation.

### 8.1 AI Assessment Calibration

Apply PRD 5.4 and TD 14.2–14.4 calibration criteria. M7-T07 records dataset composition, denominators, false passes/failures, weighted error and critical failures. Restriction or suspension does not satisfy PIL-15 by itself; any alternative must independently meet mandatory release criteria and receive applicable academic approval.

## 9. AI Workforce Implementation

AI capabilities reuse shared execution infrastructure and are implemented alongside their corresponding academic and operational domains.

They are logical capabilities, not separate services or necessarily autonomous agents.

| Task | Capability | Milestone | Acceptance criteria |
| --- | --- | --- | --- |
| AW-T01 | Marketing | M4 | Produces grounded marketing materials and respects publication approval and communication preferences. |
| AW-T02 | Admissions | M4 | Evaluates authorized evidence and produces attributable recommendations without making final admission decisions. |
| AW-T03 | Curriculum developer | M5 | Produces objective-aligned academic materials subject to technical QA, educational QA and approval. |
| AW-T04 | Quality assurance reviewer | M5 | Identifies technical and educational defects without waiving academic standards. |
| AW-T05 | Instructor | M6 | Provides accurate, curriculum-grounded explanations within applicable assistance modes. |
| AW-T06 | Engineering mentor | M6 | Provides technically sound guidance without bypassing independent assessment restrictions. |
| AW-T07 | Client and stakeholder simulator | M6 | Maintains approved scenario facts, stakeholder knowledge and interaction boundaries. |
| AW-T08 | Assessment reviewer | M7 or early M4 | Produces evidence-grounded provisional evaluations and satisfies applicable calibration restrictions. |
| AW-T09 | Learner progress analyst | M8 | Derives explainable indicators from authorized evidence without unsupported conclusions or independent restrictions. |
| AW-T10 | Learner intervention assistant | M8 | Supports proportionate, policy-authorized interventions and applicable escalation. |
| AW-T11 | Support assistant | M8 | Provides grounded routine assistance and escalates requests outside its authority. |
| AW-T12 | Operations assistant | M8 | Supports authorized operational analysis and coordination without changing policies or making unauthorized commitments. |
| AW-T13 | Workflow coordinator | From M3 | Coordinates persistent, authorized handoffs without expanding capability permissions. |
| AW-T14 | Professional development capabilities | M11 or earlier | Supports evidence-grounded career preparation, portfolio review and entrepreneurship activities without unsupported claims or external commitments. |

Professional development initially reuses applicable existing AI capabilities.

### 9.1 Capability Implementation Contract

Approve versioned contracts under TD 6.2 before dependent implementation.

### 9.2 Capability Release Workflow

Apply TD 6.3 and 14.1–14.4; verify each capability before activation and acceptance of its required milestone. M9 adds integrated evaluation. Failed evaluations require correction, approved restriction or suspension without waiving mandatory conditions.

## 10. Integrated Delivery Sequence

| Milestone | Academic production | AI workforce |
| --- | --- | --- |
| M0 | Curriculum mapping | None |
| M1 | Content standards | None |
| M2 | Repository-based initial material preparation | None |
| M3 | Evaluation datasets and reference materials | Coordinator foundations |
| M4 | Baseline and preparation assessments | Marketing, admissions and AW-T08 increment if required |
| M5 | Initial curriculum and QA | Curriculum and QA |
| M6 | Initial E1 activities and simulations | Instructor, mentor and simulator |
| M7 | Pilot assessments and calibration | Assessment reviewer |
| M8 | Remediation and intervention materials | Learner success, support and operations |
| M9 | Weeks 1–4 validated | Integrated pilot capability evaluations |
| PE | Four-week authorized delivery and evaluation | Monitor actual quality, escalation and resource usage |
| M10 | At least 16 weeks validated | Applicable commercial workflows |
| M11 | Progressive remaining curriculum and defense materials | Professional development |

Milestone boundaries represent delivery acceptance points, not rigid implementation dependencies.

Academic production may begin earlier where dependencies permit.

Required academic materials and AI capability contracts must be approved before activating dependent functionality.

Early increments of curriculum, assessment, progression and professional development capabilities must reuse the permanent implementation and retain their original task identifiers.

Partial completion of an early increment must not be reported as completion of its entire parent task. Record the parent ID, slice, applicable requirements, predecessor tasks, acceptance evidence and remaining scope. Milestone closure requires only the approved release slice and its actual dependencies; future E/C work remains open until its own gate.

### 10.1 Explicit cross-milestone execution gates

| Dependent work | Required preceding increment or decision |
| --- | --- |
| M1 privileged or approval-dependent operations | Minimum M1 identity/authorization, early M2-T07 audit and M2-T06 approval as applicable; no full M2 dependency |
| M3 real provider dispatch | Minimum M3-T09 reservation and quota controls, approved provider configuration |
| M4 baseline assessment | Shared regardless of execution: minimum M5-T01, M7-T01/T04/T08/T09/T12, applicable M7-T03/T05 verification specifications/checks and M1-T09 durable evidence; M6-T08 for repository evidence. Trusted execution: M7-T02/T03/T05 and verified isolation. AI qualitative review: M7-T06/T07 and AW-T08 approved contract, evaluation and activation. Applicant evidence must not depend on completed enrollment. |
| M4 initial pathway and onboarding | Minimum M6-T01/T09 and M7-T09; early M5-T02–T05 publication increment using early academic definitions and synthetic learners; approved curriculum availability and enrollment/access policies |
| M5 assessment-bearing publication | Applicable M7-T01/T03, reference evidence and readiness verification |
| M6 pathways and embedded AI | Early M7-T09 prerequisite/competency contract and M7-T12 assistance contract; relevant M3 and M5 capability prerequisites |
| Remaining M7 | Applicable M6 learning/evidence interfaces; reuse prior assessment and competency increments |
| M6-T12 external interface increments | Sections 5 and 11 apply. M6-T12D requires applicable M7 and M8 foundations; local work can proceed independently of governed staging. |
| M9 pilot release review | All applicable pilot slices, PE-T01, PIL-01 through PIL-25 evidence and complete deployed FR-LWS-05 verification |
| M10 commercial release | PE-T05, all applicable COM conditions, approved commercial policies and at least 16 validated weeks |
| Progressive E delivery | Applicable M6-T11, M7 advanced profiles/gates and M11 capabilities before learners need them; independent of unrelated commercial work |

Resolve these gates at task level. Do not infer that a milestone must be fully complete before one of its independent increments can start. Do not use temporary duplicate domain implementations to break dependencies.

## 11. Dependency and Decision Gates

Governing decision ownership remains in PRD 11 and TD 18.1. Record affected task IDs, authority, selected decision, approval evidence and status at the applicable gate. Bounded approved feasibility may precede selection; dependent implementation must await approval.

| Governing reference | Approval or prerequisite | Affected work / timing |
| --- | --- | --- |
| PRD 12.2; TD 17.2 | Implementation plan and repository instructions | M0 implementation |
| TD 16.1, 16.3, 18.1 | Separate preview, governed-staging and production approvals; verify $0 enforcement for development and staging | Before corresponding infrastructure commitments and deployment |
| TD 5.2–5.3, 16.3 and 18.1 | Worker hosting and independent persistent execution | Select under M2-T01A, deploy under M2-T04 before activating dependent functionality |
| PRD 4.2, 5.7, 10.1; TD 4.6, 9.9, 10.1 and 18.1 | External client, delegated identity, permitted data and academic controls | M6-T12A approval before client integration and activation; governed deployed FR-LWS-05 evidence before M9-T10 |
| TD 10.1 | Authentication mechanism and complete session contract | M1-T01B and dependent identity implementation |
| TD 5.2–5.3 | Persistent task processing library and execution/state/recovery contracts | M2-T01B and dependent workflow implementation |
| TD 3–4; 17.2 | Physical data models, invariants, state transitions, API contracts and planned verification cases | Corresponding domain implementation |
| TD 10.2 | Authorization rules | Protected operation implementation |
| TD 6.2 | AI role instructions and workflow contracts | Applicable AI implementation |
| TD 2.3; 11.5 | Provider terms, privacy conditions and pricing | Provider adoption |
| TD 8.1 | Content formats | Content management implementation |
| TD 9.1–9.2 | Trusted assessment mechanism | Trusted assessment implementation |
| TD 9.1 | Verified execution isolation | Untrusted learner code execution |
| TD 9.4–9.6 | Baseline assessment materials and applicable verification foundations | Dependent admissions assessment activation |
| PRD 8.11 | Approved academic content and assessment specifications | Dependent academic activation |
| PRD 6.2 | Inactivity and intervention thresholds | Applicable automation activation |
| PRD 6.2 | Repeated-failure escalation and intervention frequency | Applicable automation activation |
| PRD 11 | Support response commitments | Pilot launch |
| TD 15.5 | Performance measurement conditions | Performance verification |
| TD 11.4 | Privacy and retention policies | Applicable production processing and pilot launch |
| TD 14.1–14.4 | AI release evaluations | Applicable capability activation |
| TD 14.5–14.8 | Actual operating cost projections | Paid commitments and pilot launch |
| PRD 11; TD 12.5 | Tuition, currencies and installment schedules | Dependent commercial payment implementation |
| PRD 11; TD 12.5 | Refund, grace-period and financial restriction policies | Dependent commercial payment implementation |
| PRD 10.8 | Commercial availability, recovery and support commitments | Commercial launch |
| PRD 11; TD 8.5 | Credential name, issuer and verification privacy | Dependent certification implementation |
| PRD 11; TD 8.5 | Financial conditions for credential issuance | Applicable credential issuance |
| PRD 11; TD 8.5 | Graduate access and support policies | Graduation |
| PRD 11; TD 18.1 | Approved governing baselines, academic policy extracts, consolidated mappings and P+ pilot slices | Implementation plan approval |
| PRD 11; TD 18.1 | Enrollment opportunity identity, reapplication and independent access/deferral matrix | Affected admissions/enrollment implementation |
| PRD 11; TD 18.1 | Attempt lifecycle, resubmission, prior competence, automatic vs human decisions, academic correction and dependent progression | Affected assessment/progression implementation |
| PRD 11; TD 18.1 | Review independence and publication/approval authority matrix | Affected publication and consequential review implementation |
| PRD 11; TD 18.1 | Notification event identity, recipients and essential/optional rules | Notification workflow implementation |
| PRD 11; TD 18.1 | Storage/email providers and artifact lifecycle contracts | Dependent integration implementation |
| PRD 11; TD 18.1 | Trusted execution threat model, provider acceptance and runtime profiles | Dependent trusted assessment implementation; actual isolation evidence before untrusted execution |
| PRD 11; TD 18.1 | Retry, timeout, concurrency, idempotency, external intent and reconciliation contracts | Corresponding operation implementation or approved bounded provider evaluation |
| PRD 11; TD 18.1 | Model configuration, fallback, evaluation datasets and thresholds | Applicable capability implementation or activation as required by governing design |
| PRD 11; TD 18.1 | Payment provider, allocation, mismatch, reversal and access rules | Dependent commercial payment implementation |
| PRD 11; TD 18.1 | Pilot evaluation method and commercial decision criteria | M9-T10 acceptance and pilot launch (established by PE-T01) |

## 12. Requirements Traceability

The owner approved the revised traceability register v0.4 and all 39 P+ pilot boundaries recorded in Section 3 of the register. Preliminary baseline reconciliation for M0-T01 is complete. It confirmed all 459 identifiers and release classifications, checked the design and task references, and resolved the identified mapping and unnumbered-obligation gaps. This record closes the preliminary planning items identified in TD Section 18.3. Task-level coverage, implementation and verification are tracked separately under Sections 12.1 and 12.2.

The owner-approved MVP amendment adds FR-LWS-05 and M6-T12. The original 459-ID reconciliation and owner-approved P+ boundaries remain historical baseline evidence. Apply the new deployed verification gate before M9-T10.

### 12.1 Before Implementation

Confirm applicable mappings, approved slice, detailed contracts, decisions and verification cases before dependent tasks. Physical schemas and executable tests may be resolved incrementally.

### 12.2 After Implementation

Record independent design, task mapping, implementation and verification status and actual evidence in the register. Parent task completion alone does not establish requirement satisfaction.

### 12.3 Register Certification

Approve planning coverage as v1.0 only after reconciliation; actual implementation and verification remain separate. No further general planning audit is required unless a material gap is discovered.

## 13. Development Environments

| Environment | Purpose |
| --- | --- |
| Development | Local implementation and verification |
| Test | Automated verification using isolated synthetic data |
| Hosted development preview | Continuing actual application with authenticated access and synthetic data; independent of staging acceptance |
| Staging | Governed incremental deployment and milestone acceptance |
| Production | Authorized pilot and commercial delivery |

A synthetic hosted development preview may precede governed staging with separate authorization and evidence. Governed staging remains a prerequisite for milestone and release acceptance.

Production infrastructure must be prepared before pilot launch.

Separate paid infrastructure for every environment is not required.

Where infrastructure is shared, maintain appropriate isolation through separate:

- Databases and database roles.
- Application credentials and configuration.
- Storage namespaces and access permissions.
- Integration credentials and execution limits.
- Deployment controls.
- Test and production data.

Production learner data must not be used for routine development or testing.

Staging failures, test execution and deployment operations must not modify production learner records.

Shared infrastructure is acceptable only where applicable security, isolation, recovery and resource requirements can be demonstrated.

## 14. Testing and Quality Assurance

Apply TD 15 and SKILL.md risk-based verification. Use actual PostgreSQL concurrent transactions, failure injection, provider acceptance, isolation and actual-model evaluation where applicable; mocks cannot replace required real evidence. Maintain baseline usability, accessibility, security and reliability. Integrated audits supplement task verification; avoid unnecessary repetition.

### 14.1 Pilot Service Objectives

Use TD 13.1 and 15.5 targets and approved measurement conditions for M9-T05; distinguish external dependency failures from core availability.

## 15. Continuous Integration and Deployment

CI/CD must be established during M0.

Continuous integration performs applicable linting, type checking, tests, builds, contract checks and security checks.

Deployment must use controlled source revisions, locked dependencies and reproducible configuration.

Staging deployment follows successful applicable CI checks.

Each completed milestone requires deployed functionality verification.

Production deployment requires explicit authorization.

### 15.1 Deployment Controls

- Protect deployment credentials and restrict workflow permissions.
- Prevent untrusted learner code from accessing deployment infrastructure.
- Use environment-specific configuration and secrets.
- Verify database migrations before deployment.
- Control migration execution independently of ordinary application startup.
- Verify applicable health checks after deployment.
- Maintain compatible rollback and recovery procedures.
- Record deployed source revisions and verification outcomes.

Application deployment does not automatically authorize academic publication, AI capability activation or policy changes.

### 15.2 Operational Recovery

Basic monitoring, protected off-server backups and recovery arrangements must be verified before persistent hosted data is introduced during M0.

Workflow-specific monitoring and recovery are introduced during M2.

Recovery procedures must evolve alongside application capabilities.

Comprehensive restoration, workflow reconciliation and operational recovery verification are required before pilot launch and following applicable material changes.

Database restoration must not be used as a routine application rollback mechanism.

## 16. Completion and Acceptance

### 16.1 Task Definition of Done

An implementation task is complete when:

- Approved scope and applicable acceptance criteria are satisfied.
- Requirement mappings and architectural coverage are verified.
- Relevant automated tests pass.
- Applicable linting, type checking and builds pass.
- Security and authorization boundaries are respected.
- Applicable migrations and failure behavior are verified.
- Academic QA and AI evaluations are completed where required.
- Necessary documentation and configuration are updated.
- Outstanding issues and assumptions are reported.
- Changes are reviewed and recorded in version control.

Logically related changes may be committed together where appropriate, provided task-level verification and traceability remain clear.

### 16.2 Milestone Definition of Done

A milestone is complete when:

- All tasks and dependent increments required for the approved milestone slice are complete; later parent-task scope remains open.
- Applicable requirement mappings and acceptance conditions are verified.
- Applicable integration and regression checks pass.
- CI checks pass.
- Staging deployment succeeds.
- Deployed functionality is verified.
- Blocking defects are resolved.
- Traceability and implementation records are updated.
- Milestone closure is explicitly approved.

### 16.3 Release Definition of Done

A release requires all applicable technical, academic, security, privacy, operational and business readiness gates.

Milestone completion does not independently authorize public launch, learner enrollment, commercial operations or certification.

Unresolved critical defects and unmet mandatory release conditions prevent release.

## 17. Implementation Reporting

Use the concise report format in AGENTS.md, including actual verification results, outstanding issues and explicit assumptions or None. Do not claim unverified completion.

## 18. Repository Organization

Use the approved monorepo structure in README.md and TD 17.1. Introduce directories when needed; keep capability contracts in applicable backend modules and protect restricted evaluation and assessment artifacts.

## 19. Scope and Change Management

Approved architectural exclusions remain governed by the Technical Design.

Do not introduce unnecessary infrastructure, custom replacements for established capabilities, unrestricted AI autonomy or disposable proof-of-concept applications.

Material changes to requirements, architecture, academic standards, budget or delivery scope require explicit approval.

Record consequential decisions in the applicable governing document or architectural decision record.

Implementation sequencing may be adjusted to satisfy verified dependencies without weakening approved requirements or acceptance conditions.

Avoid duplicating authoritative information across documents.

## 20. Release Strategy

### 20.1 Free Pilot

Conduct a controlled four-week pilot with 5–10 selected learners after M9 readiness approval and explicit launch authorization. Verify the complete learning cycle through the web without an external account or paid subscription and the full PRD §4.2 learning capability set in at least one approved external client. Individual external use is optional. Publish the approved pilot curriculum and Engagement 1 slice; the remaining program curriculum follows its existing release gates.

Execute PE-T01 through PE-T05 at their defined gates. Use verified academic, learner, workload, reliability, cost and commercial-interest evidence to prioritize improvements and decide whether limited paid enrollment should be considered. Record unresolved risks and owner decision. Positive feedback or free participation does not establish purchasing demand.

### 20.2 Commercial Launch

Proceed after PE-T05, applicable pilot findings are addressed, COM-01 through COM-11 are satisfied, at least 16 weeks of curriculum are validated and commercial launch is explicitly authorized.

Required commercial capabilities must not be deferred merely because their implementation tasks belong to a later milestone.

### 20.3 Progressive Program Delivery

Continue curriculum production, professional development, academic progression and graduation capabilities according to learner needs and approved release dependencies.

Maintain safeguards against learners progressing into unavailable or unvalidated required academic pathways.

### 20.4 Certification

Activate certification only after applicable academic, operational, credential and issuance requirements are satisfied.

Academic eligibility and applicable financial issuance conditions must remain distinct.

## 21. Implementation Authorization

The approved baseline reconciliation and 39 P+ boundaries remain in effect. M0-T01 through M0-T05 are complete and their existing evidence is retained. M0-T07 is complete. M0-T06 and M0-T08 remain partially verified. The owner-only synthetic preview may continue within its approved scope. M0 closure remains blocked pending governed-staging verification and explicit owner approval. M1-T01A is approved. Local implementation evidence is recorded for M1-T01B and M1-T02 through M1-T05. M1-T04 privileged exposure, operational recovery and real owner activation remain gated. M1-T05 defines async contracts, with live execution assigned to the applicable M2 tasks. Local implementation and verification evidence is recorded for the M1-T06 public, participant and staff security shell. The early M2-T07 audit foundation for staff authorization has local evidence, with deployed and cross-domain audit acceptance still open. The early M2-T06 approval foundation has local evidence for ordinary scoped staff grants. The owner approved the M1-T07 workflow for the engagement passing threshold at 70%. Local evidence covers immutable versions, bound independent review and owner approval, prospective activation and restoration, and exact historical lookup. Integration with learner and academic records, other policy types and real privileged operations retain their applicable gates, including the Section 10.1 audit and approval gates. M1-T08 has local evidence for the already-approved own-profile access and correction increment. The remaining privacy workflows require owner approval of the applicable policy and reviewer boundaries recorded in the permission matrix. M1-T09 is the next independent local candidate for storage evaluation, subject to separate owner authorization and the applicable storage decision before provider-dependent work. Independent later increments require their own authorization and applicable decisions. Privileged exposure requires approved audit access, retention and recovery, runtime privileges and human rationale handling in addition to the existing activation conditions. Governed staging, provider provisioning, external client activation, learner release and production deployment each retain their own authorization and evidence gates.

## 22. Assumptions and limitations

No new business or academic policies are assumed. Discovery and Feasibility v1.1 and Program Design v1.1 were reviewed during baseline reconciliation. Provider candidates, detailed academic allocations and task contracts remain subject to their applicable gates. No provider terms, actual costs, execution isolation, software implementation or test results have been verified through this planning revision. The earlier claimed deferral of architectural coverage is not independently established and is not used as an approval shortcut.
